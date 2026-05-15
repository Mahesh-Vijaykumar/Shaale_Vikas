import os

base_dir = "/home/zoro/android app"

# activity_create_need.xml
create_xml = """<?xml version="1.0" encoding="utf-8"?>
<androidx.coordinatorlayout.widget.CoordinatorLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <com.google.android.material.appbar.AppBarLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content">
        <androidx.appcompat.widget.Toolbar
            android:id="@+id/toolbarCreate"
            android:layout_width="match_parent"
            android:layout_height="?attr/actionBarSize"
            app:title="Create Micro-Need"
            app:titleTextColor="@color/white"
            android:background="?attr/colorPrimary" />
    </com.google.android.material.appbar.AppBarLayout>

    <androidx.core.widget.NestedScrollView
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:padding="16dp"
        app:layout_behavior="@string/appbar_scrolling_view_behavior">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical">

            <com.google.android.material.textfield.TextInputLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:hint="Need Title (e.g., Computer Lab)">
                <com.google.android.material.textfield.TextInputEditText
                    android:id="@+id/etTitle"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content" />
            </com.google.android.material.textfield.TextInputLayout>

            <com.google.android.material.textfield.TextInputLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:hint="Draft Description or Prompt">
                <com.google.android.material.textfield.TextInputEditText
                    android:id="@+id/etDescription"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:lines="4"
                    android:gravity="top|start" />
            </com.google.android.material.textfield.TextInputLayout>

            <Button
                android:id="@+id/btnGenAI"
                style="@style/Widget.MaterialComponents.Button.OutlinedButton"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:layout_gravity="end"
                android:text="✨ GenAI: Enhance Draft"
                app:icon="@android:drawable/ic_menu_edit" />
                
            <ProgressBar
                android:id="@+id/pbGenAI"
                android:layout_width="24dp"
                android:layout_height="24dp"
                android:layout_gravity="end"
                android:visibility="gone" />

            <com.google.android.material.textfield.TextInputLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:hint="Estimated Cost (₹)">
                <com.google.android.material.textfield.TextInputEditText
                    android:id="@+id/etCost"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:inputType="numberDecimal" />
            </com.google.android.material.textfield.TextInputLayout>

            <Button
                android:id="@+id/btnUploadPhoto"
                style="@style/Widget.MaterialComponents.Button.TextButton"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:text="Upload Project Photo"
                app:icon="@android:drawable/ic_menu_camera" />

            <Button
                android:id="@+id/btnSubmit"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="24dp"
                android:text="Publish Micro-Need" />

        </LinearLayout>
    </androidx.core.widget.NestedScrollView>

</androidx.coordinatorlayout.widget.CoordinatorLayout>
"""
with open(os.path.join(base_dir, "app/src/main/res/layout/activity_create_need.xml"), "w") as f:
    f.write(create_xml)

# GenAIAssistant.kt
genai_kt = """package com.shaalevikas.core

import kotlinx.coroutines.delay

class GenAIAssistant {
    /**
     * Simulates calling a GenAI model (like Gemini) to expand a short prompt into a compelling description.
     */
    suspend fun enhanceDescription(prompt: String): String {
        delay(1500) // Simulate network delay
        if (prompt.isBlank()) return ""
        
        return "This critical initiative focuses on '$prompt'. " +
               "By fulfilling this micro-need, we will significantly elevate the learning environment " +
               "and directly impact the educational outcomes of our rural students. " +
               "Your support bridges the resource gap and builds a foundation for a brighter future."
    }
}
"""
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/core/GenAIAssistant.kt"), "w") as f:
    f.write(genai_kt)

# CreateNeedActivity.kt
create_kt = """package com.shaalevikas.ui.admin

import android.os.Bundle
import android.view.View
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import com.shaalevikas.core.GenAIAssistant
import com.shaalevikas.data.models.MicroNeed
import com.shaalevikas.data.repositories.NeedsRepository
import com.shaalevikas.databinding.ActivityCreateNeedBinding
import kotlinx.coroutines.launch

class CreateNeedActivity : AppCompatActivity() {

    private lateinit var binding: ActivityCreateNeedBinding
    private val repository = NeedsRepository()
    private val genAIAssistant = GenAIAssistant()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityCreateNeedBinding.inflate(layoutInflater)
        setContentView(binding.root)

        setSupportActionBar(binding.toolbarCreate)
        supportActionBar?.setDisplayHomeAsUpEnabled(true)

        binding.btnGenAI.setOnClickListener {
            val draft = binding.etDescription.text.toString()
            if (draft.isNotEmpty()) {
                enhanceWithGenAI(draft)
            } else {
                Toast.makeText(this, "Please write a short prompt first.", Toast.LENGTH_SHORT).show()
            }
        }

        binding.btnUploadPhoto.setOnClickListener {
            // Simulated Image Upload to Firebase Storage
            Toast.makeText(this, "Simulating Photo Upload to Firebase Storage...", Toast.LENGTH_SHORT).show()
        }

        binding.btnSubmit.setOnClickListener {
            publishNeed()
        }
    }

    private fun enhanceWithGenAI(draft: String) {
        binding.btnGenAI.visibility = View.GONE
        binding.pbGenAI.visibility = View.VISIBLE
        binding.etDescription.isEnabled = false

        lifecycleScope.launch {
            val enhancedText = genAIAssistant.enhanceDescription(draft)
            binding.etDescription.setText(enhancedText)
            
            binding.btnGenAI.visibility = View.VISIBLE
            binding.pbGenAI.visibility = View.GONE
            binding.etDescription.isEnabled = true
        }
    }

    private fun publishNeed() {
        val title = binding.etTitle.text.toString().trim()
        val desc = binding.etDescription.text.toString().trim()
        val costStr = binding.etCost.text.toString().trim()

        if (title.isEmpty() || desc.isEmpty() || costStr.isEmpty()) {
            Toast.makeText(this, "Please fill all fields.", Toast.LENGTH_SHORT).show()
            return
        }

        val cost = costStr.toDoubleOrNull() ?: 0.0

        val newNeed = MicroNeed(
            title = title,
            description = desc,
            costEstimate = cost,
            imageUrl = "https://example.com/placeholder.jpg" // From mocked Firebase Storage
        )

        binding.btnSubmit.isEnabled = false
        lifecycleScope.launch {
            val success = repository.addNeed(newNeed)
            if (success) {
                Toast.makeText(this@CreateNeedActivity, "Micro-Need published successfully!", Toast.LENGTH_SHORT).show()
                finish()
            } else {
                Toast.makeText(this@CreateNeedActivity, "Failed to publish.", Toast.LENGTH_SHORT).show()
                binding.btnSubmit.isEnabled = true
            }
        }
    }

    override fun onSupportNavigateUp(): Boolean {
        onBackPressedDispatcher.onBackPressed()
        return true
    }
}
"""
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/ui/admin/CreateNeedActivity.kt"), "w") as f:
    f.write(create_kt)

# DashboardActivity.kt (Update with Real-time Snapshots & Navigation)
dashboard_kt = """package com.shaalevikas.ui.dashboard

import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.recyclerview.widget.LinearLayoutManager
import com.google.firebase.firestore.FirebaseFirestore
import com.google.firebase.firestore.Query
import com.shaalevikas.data.models.MicroNeed
import com.shaalevikas.databinding.ActivityDashboardBinding
import com.shaalevikas.ui.admin.CreateNeedActivity

class DashboardActivity : AppCompatActivity() {

    private lateinit var binding: ActivityDashboardBinding
    private lateinit var adapter: NeedsAdapter
    private val firestore = FirebaseFirestore.getInstance()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityDashboardBinding.inflate(layoutInflater)
        setContentView(binding.root)

        setupRecyclerView()
        setupRealTimeUpdates()

        binding.fabAddNeed.setOnClickListener {
            // Navigate to Create Need (Admin Only, ideally protected by Auth rules)
            startActivity(Intent(this, CreateNeedActivity::class.java))
        }
    }

    private fun setupRecyclerView() {
        adapter = NeedsAdapter(emptyList()) { need ->
            val intent = android.content.Intent(this, com.shaalevikas.ui.needs.NeedDetailsActivity::class.java).apply {
                putExtra("EXTRA_ID", need.id)
                putExtra("EXTRA_TITLE", need.title)
                putExtra("EXTRA_DESC", need.description)
                putExtra("EXTRA_IMAGE_URL", need.imageUrl)
                putExtra("EXTRA_COST", need.costEstimate)
                putExtra("EXTRA_PLEDGED", need.pledgedAmount)
            }
            startActivity(intent)
        }
        binding.rvNeeds.layoutManager = LinearLayoutManager(this)
        binding.rvNeeds.adapter = adapter
    }

    private fun setupRealTimeUpdates() {
        firestore.collection("needs")
            .whereEqualTo("isFulfilled", false)
            .orderBy("timestamp", Query.Direction.DESCENDING)
            .addSnapshotListener { snapshot, error ->
                if (error != null) {
                    // Handle error
                    return@addSnapshotListener
                }
                
                if (snapshot != null) {
                    val needsList = snapshot.toObjects(MicroNeed::class.java)
                    adapter.updateData(needsList)
                }
            }
    }
}
"""
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/ui/dashboard/DashboardActivity.kt"), "w") as f:
    f.write(dashboard_kt)


# AndroidManifest.xml Update
manifest_path = os.path.join(base_dir, "app/src/main/AndroidManifest.xml")
with open(manifest_path, "r") as f:
    manifest_data = f.read()

# Make sure CreateNeedActivity is in the manifest
if "CreateNeedActivity" not in manifest_data:
    manifest_data = manifest_data.replace("</application>", "    <activity android:name=\".ui.admin.CreateNeedActivity\" />\n    </application>")
    with open(manifest_path, "w") as f:
        f.write(manifest_data)

print("Admin Flow and Real-time updates scaffolding complete!")
