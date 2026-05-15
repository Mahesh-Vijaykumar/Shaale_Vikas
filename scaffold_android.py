import os

base_dir = "/home/zoro/android app"

dirs = [
    "app/src/main/java/com/shaalevikas/core",
    "app/src/main/java/com/shaalevikas/data/models",
    "app/src/main/java/com/shaalevikas/data/repositories",
    "app/src/main/java/com/shaalevikas/ui/auth",
    "app/src/main/java/com/shaalevikas/ui/dashboard",
    "app/src/main/java/com/shaalevikas/ui/needs",
    "app/src/main/java/com/shaalevikas/ui/admin",
    "app/src/main/res/layout",
    "app/src/main/res/values",
    "app/src/main/res/drawable",
    "app/src/main/res/mipmap-anydpi-v26",
]

for d in dirs:
    os.makedirs(os.path.join(base_dir, d), exist_ok=True)

# Write settings.gradle.kts
with open(os.path.join(base_dir, "settings.gradle.kts"), "w") as f:
    f.write("""pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "Shaale-Vikas"
include(":app")
""")

# Write build.gradle.kts (Project)
with open(os.path.join(base_dir, "build.gradle.kts"), "w") as f:
    f.write("""// Top-level build file where you can add configuration options common to all sub-projects/modules.
plugins {
    id("com.android.application") version "8.2.0" apply false
    id("org.jetbrains.kotlin.android") version "1.9.0" apply false
    id("com.google.gms.google-services") version "4.4.0" apply false
}
""")

# Write app/build.gradle.kts
with open(os.path.join(base_dir, "app", "build.gradle.kts"), "w") as f:
    f.write("""plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("com.google.gms.google-services")
}

android {
    namespace = "com.shaalevikas"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.shaalevikas"
        minSdk = 23
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"

        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_1_8
        targetCompatibility = JavaVersion.VERSION_1_8
    }
    kotlinOptions {
        jvmTarget = "1.8"
    }
    buildFeatures {
        viewBinding = true
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.12.0")
    implementation("androidx.appcompat:appcompat:1.6.1")
    implementation("com.google.android.material:material:1.11.0")
    implementation("androidx.constraintlayout:constraintlayout:2.1.4")
    
    // Firebase
    implementation(platform("com.google.firebase:firebase-bom:32.7.1"))
    implementation("com.google.firebase:firebase-analytics")
    implementation("com.google.firebase:firebase-auth-ktx")
    implementation("com.google.firebase:firebase-firestore-ktx")
    implementation("com.google.firebase:firebase-storage-ktx")

    // Glide for image loading
    implementation("com.github.bumptech.glide:glide:4.16.0")

    // Coroutines
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.3")

    testImplementation("junit:junit:4.13.2")
    androidTestImplementation("androidx.test.ext:junit:1.1.5")
    androidTestImplementation("androidx.test.espresso:espresso-core:3.5.1")
}
""")

# Write AndroidManifest.xml
with open(os.path.join(base_dir, "app/src/main/AndroidManifest.xml"), "w") as f:
    f.write("""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" android:maxSdkVersion="32" />
    <uses-permission android:name="android.permission.READ_MEDIA_IMAGES" />

    <application
        android:name=".ShaaleVikasApp"
        android:allowBackup="true"
        android:dataExtractionRules="@xml/data_extraction_rules"
        android:fullBackupContent="@xml/backup_rules"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/Theme.ShaaleVikas"
        tools:targetApi="31">
        
        <activity
            android:name=".ui.dashboard.DashboardActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
        
        <activity android:name=".ui.auth.LoginActivity" />
        <activity android:name=".ui.needs.NeedDetailsActivity" />
        <activity android:name=".ui.admin.ManageNeedsActivity" />
        
    </application>

</manifest>
""")

# Write Application class
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/ShaaleVikasApp.kt"), "w") as f:
    f.write("""package com.shaalevikas

import android.app.Application

class ShaaleVikasApp : Application() {
    override fun onCreate() {
        super.onCreate()
        // Initialize Firebase if needed, though it auto-initializes.
    }
}
""")

# Write DashboardActivity
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/ui/dashboard/DashboardActivity.kt"), "w") as f:
    f.write("""package com.shaalevikas.ui.dashboard

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import com.shaalevikas.R

class DashboardActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_dashboard)
    }
}
""")

# Write some basic resources
with open(os.path.join(base_dir, "app/src/main/res/values/strings.xml"), "w") as f:
    f.write("""<resources>
    <string name="app_name">Shaale-Vikas</string>
</resources>
""")

with open(os.path.join(base_dir, "app/src/main/res/values/colors.xml"), "w") as f:
    f.write("""<resources>
    <color name="black">#FF000000</color>
    <color name="white">#FFFFFFFF</color>
    <color name="primary">#1976D2</color>
    <color name="primary_variant">#115293</color>
    <color name="secondary">#FF9800</color>
    <color name="secondary_variant">#F57C00</color>
    <color name="background">#FAFAFA</color>
</resources>
""")

with open(os.path.join(base_dir, "app/src/main/res/values/themes.xml"), "w") as f:
    f.write("""<resources xmlns:tools="http://schemas.android.com/tools">
    <style name="Base.Theme.ShaaleVikas" parent="Theme.Material3.DayNight.NoActionBar">
        <!-- Customize your light theme here. -->
        <!-- <item name="colorPrimary">@color/my_light_primary</item> -->
    </style>

    <style name="Theme.ShaaleVikas" parent="Base.Theme.ShaaleVikas" />
</resources>
""")

with open(os.path.join(base_dir, "app/src/main/res/layout/activity_dashboard.xml"), "w") as f:
    f.write("""<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout 
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".ui.dashboard.DashboardActivity">

    <TextView
        android:id="@+id/textViewTitle"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Shaale-Vikas Dashboard"
        android:textSize="24sp"
        android:textStyle="bold"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent" />

</androidx.constraintlayout.widget.ConstraintLayout>
""")

# Create res/xml directory and backup_rules.xml, data_extraction_rules.xml
os.makedirs(os.path.join(base_dir, "app/src/main/res/xml"), exist_ok=True)
with open(os.path.join(base_dir, "app/src/main/res/xml/backup_rules.xml"), "w") as f:
    f.write("""<?xml version="1.0" encoding="utf-8"?>
<full-backup-content>
    <include domain="sharedpref" path="."/>
</full-backup-content>
""")
with open(os.path.join(base_dir, "app/src/main/res/xml/data_extraction_rules.xml"), "w") as f:
    f.write("""<?xml version="1.0" encoding="utf-8"?>
<data-extraction-rules>
    <cloud-backup>
        <include domain="sharedpref" path="."/>
    </cloud-backup>
</data-extraction-rules>
""")

print("Scaffolding complete!")
