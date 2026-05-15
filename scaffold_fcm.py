import os

base_dir = "/home/zoro/android app"

# 1. Update app/build.gradle.kts
gradle_path = os.path.join(base_dir, "app/build.gradle.kts")
with open(gradle_path, "r") as f:
    gradle_content = f.read()

if "firebase-messaging-ktx" not in gradle_content:
    gradle_content = gradle_content.replace(
        "implementation(\"com.google.firebase:firebase-storage-ktx\")",
        "implementation(\"com.google.firebase:firebase-storage-ktx\")\n    implementation(\"com.google.firebase:firebase-messaging-ktx\")"
    )
    with open(gradle_path, "w") as f:
        f.write(gradle_content)

# 2. Create MyFirebaseMessagingService.kt
fcm_kt = """package com.shaalevikas.core

import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.Context
import android.os.Build
import androidx.core.app.NotificationCompat
import com.google.firebase.messaging.FirebaseMessagingService
import com.google.firebase.messaging.RemoteMessage

class MyFirebaseMessagingService : FirebaseMessagingService() {

    override fun onMessageReceived(remoteMessage: RemoteMessage) {
        super.onMessageReceived(remoteMessage)

        // Extract title and body from the FCM payload
        val title = remoteMessage.notification?.title ?: "Great News!"
        val body = remoteMessage.notification?.body ?: "A project has been fully funded."

        showNotification(title, body)
    }

    override fun onNewToken(token: String) {
        super.onNewToken(token)
        // TODO: Send the new FCM token to your Firestore users collection
    }

    private fun showNotification(title: String, body: String) {
        val notificationManager = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        val channelId = "shaale_vikas_channel"

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                channelId,
                "Shaale-Vikas Notifications",
                NotificationManager.IMPORTANCE_HIGH
            )
            notificationManager.createNotificationChannel(channel)
        }

        val notification = NotificationCompat.Builder(this, channelId)
            .setContentTitle(title)
            .setContentText(body)
            .setSmallIcon(android.R.drawable.ic_dialog_info) // Fallback icon
            .setAutoCancel(true)
            .build()

        notificationManager.notify(System.currentTimeMillis().toInt(), notification)
    }
}
"""
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/core/MyFirebaseMessagingService.kt"), "w") as f:
    f.write(fcm_kt)

# 3. Update AndroidManifest.xml
manifest_path = os.path.join(base_dir, "app/src/main/AndroidManifest.xml")
with open(manifest_path, "r") as f:
    manifest_data = f.read()

if "MyFirebaseMessagingService" not in manifest_data:
    service_decl = """
        <service
            android:name=".core.MyFirebaseMessagingService"
            android:exported="true">
            <intent-filter>
                <action android:name="com.google.firebase.MESSAGING_EVENT" />
            </intent-filter>
        </service>
    </application>"""
    manifest_data = manifest_data.replace("</application>", service_decl)
    
    # Add POST_NOTIFICATIONS permission for Android 13+
    permission_decl = """    <uses-permission android:name="android.permission.READ_MEDIA_IMAGES" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />"""
    manifest_data = manifest_data.replace("<uses-permission android:name=\"android.permission.READ_MEDIA_IMAGES\" />", permission_decl)
    
    with open(manifest_path, "w") as f:
        f.write(manifest_data)

# 4. Create Cloud Functions skeleton
funcs_dir = os.path.join(base_dir, "firebase-functions")
os.makedirs(funcs_dir, exist_ok=True)

cloud_js = """const functions = require("firebase-functions");
const admin = require("firebase-admin");
admin.initializeApp();

// Cloud Function triggered when a Micro-Need is updated
exports.checkFundingStatus = functions.firestore
    .document("needs/{needId}")
    .onUpdate(async (change, context) => {
        const newValue = change.after.data();
        const previousValue = change.before.data();

        // Check if the need just became fully funded
        const reachedGoal = newValue.pledgedAmount >= newValue.costEstimate;
        const wasNotFunded = previousValue.pledgedAmount < previousValue.costEstimate;

        if (reachedGoal && wasNotFunded) {
            // Send FCM Notification to all users subscribed to the 'alumni' topic
            const payload = {
                notification: {
                    title: "Goal Reached! 🎉",
                    body: `The project "${newValue.title}" is now fully funded! Thank you to all donors.`,
                }
            };

            return admin.messaging().sendToTopic("alumni", payload);
        }

        return null;
    });
"""
with open(os.path.join(funcs_dir, "index.js"), "w") as f:
    f.write(cloud_js)

# 5. Update NeedsRepository.kt to automatically mark as fulfilled if goal is reached
repo_path = os.path.join(base_dir, "app/src/main/java/com/shaalevikas/data/repositories/NeedsRepository.kt")
with open(repo_path, "r") as f:
    repo_data = f.read()

if "val isFulfilled = newPledged >= costEstimate" not in repo_data:
    old_update = """                // Update need doc
                transaction.update(needRef, "pledgedAmount", newPledged)"""
    new_update = """                val costEstimate = needSnapshot.getDouble("costEstimate") ?: 0.0
                val isFulfilled = newPledged >= costEstimate

                // Update need doc
                transaction.update(needRef, "pledgedAmount", newPledged)
                if (isFulfilled) {
                    transaction.update(needRef, "isFulfilled", true)
                }"""
    repo_data = repo_data.replace(old_update, new_update)
    with open(repo_path, "w") as f:
        f.write(repo_data)

print("FCM Push Notifications scaffolding complete!")
