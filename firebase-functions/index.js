const functions = require("firebase-functions");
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
