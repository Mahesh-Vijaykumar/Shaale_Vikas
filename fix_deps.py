import os

base_dir = "/home/zoro/android app"

gradle_path = os.path.join(base_dir, "app/build.gradle.kts")
with open(gradle_path, "r") as f:
    content = f.read()

# Add missing dependencies
deps_to_add = """
    // Lifecycle components
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.7.0")
    
    // Coroutines Play Services for Firebase await()
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-play-services:1.7.3")
"""

if "lifecycle-runtime-ktx" not in content:
    content = content.replace(
        "implementation(\"org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.3\")",
        "implementation(\"org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.3\")" + deps_to_add
    )
    with open(gradle_path, "w") as f:
        f.write(content)

print("Dependencies fixed")
