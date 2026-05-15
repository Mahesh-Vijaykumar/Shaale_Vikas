import os

base_dir = "/home/zoro/android app"

# dialog_pledge.xml
dialog_xml = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="vertical"
    android:padding="24dp">

    <TextView
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Make a Pledge"
        android:textSize="20sp"
        android:textStyle="bold"
        android:layout_marginBottom="16dp" />

    <com.google.android.material.textfield.TextInputLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Pledge Amount (₹)">

        <com.google.android.material.textfield.TextInputEditText
            android:id="@+id/etPledgeAmount"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:inputType="numberDecimal" />
    </com.google.android.material.textfield.TextInputLayout>
</LinearLayout>
"""
with open(os.path.join(base_dir, "app/src/main/res/layout/dialog_pledge.xml"), "w") as f:
    f.write(dialog_xml)


# NeedsRepository.kt
repo_kt = """package com.shaalevikas.data.repositories

import com.google.firebase.firestore.FirebaseFirestore
import com.shaalevikas.data.models.MicroNeed
import com.shaalevikas.data.models.Pledge
import kotlinx.coroutines.tasks.await

class NeedsRepository {
    private val firestore = FirebaseFirestore.getInstance()
    private val needsCollection = firestore.collection("needs")
    private val pledgesCollection = firestore.collection("pledges")

    suspend fun getActiveNeeds(): List<MicroNeed> {
        return try {
            val snapshot = needsCollection
                .whereEqualTo("isFulfilled", false)
                .get()
                .await()
            snapshot.toObjects(MicroNeed::class.java)
        } catch (e: Exception) {
            emptyList()
        }
    }

    suspend fun addNeed(need: MicroNeed): Boolean {
        return try {
            val documentRef = needsCollection.document()
            val newNeed = need.copy(id = documentRef.id)
            documentRef.set(newNeed).await()
            true
        } catch (e: Exception) {
            false
        }
    }

    suspend fun submitPledge(needId: String, amount: Double, donorName: String, donorMobile: String): Boolean {
        val needRef = needsCollection.document(needId)
        val pledgeRef = pledgesCollection.document()
        
        return try {
            firestore.runTransaction { transaction ->
                val needSnapshot = transaction.get(needRef)
                val currentPledged = needSnapshot.getDouble("pledgedAmount") ?: 0.0
                val newPledged = currentPledged + amount

                // Create pledge object
                val pledge = Pledge(
                    id = pledgeRef.id,
                    needId = needId,
                    donorName = donorName,
                    donorMobile = donorMobile,
                    amount = amount
                )

                // Update need doc
                transaction.update(needRef, "pledgedAmount", newPledged)
                // Save pledge doc
                transaction.set(pledgeRef, pledge)
            }.await()
            true
        } catch (e: Exception) {
            false
        }
    }
}
"""
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/data/repositories/NeedsRepository.kt"), "w") as f:
    f.write(repo_kt)


# DashboardActivity.kt (Update Intent to pass NEED_ID)
dashboard_kt = """package com.shaalevikas.ui.dashboard

import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.recyclerview.widget.LinearLayoutManager
import com.shaalevikas.data.models.MicroNeed
import com.shaalevikas.databinding.ActivityDashboardBinding

class DashboardActivity : AppCompatActivity() {

    private lateinit var binding: ActivityDashboardBinding
    private lateinit var adapter: NeedsAdapter

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityDashboardBinding.inflate(layoutInflater)
        setContentView(binding.root)

        setupRecyclerView()
        loadMockData()

        binding.fabAddNeed.setOnClickListener {
            // TODO: Navigate to Admin Create Need Activity
            Toast.makeText(this, "Add Need Clicked", Toast.LENGTH_SHORT).show()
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

    private fun loadMockData() {
        // Mocking some data for visual demonstration
        val mockNeeds = listOf(
            MicroNeed(
                id = "mock_need_1",
                title = "Computer Lab Renovation",
                description = "We need to upgrade our old desktop computers to support modern coding curriculum for 8th-10th graders.",
                costEstimate = 150000.0,
                pledgedAmount = 45000.0,
                imageUrl = "https://example.com/computer_lab.jpg"
            ),
            MicroNeed(
                id = "mock_need_2",
                title = "Library Books Update",
                description = "Adding new encyclopedias and science fiction books to our school library.",
                costEstimate = 20000.0,
                pledgedAmount = 15000.0,
                imageUrl = "https://example.com/library.jpg"
            )
        )
        adapter.updateData(mockNeeds)
    }
}
"""
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/ui/dashboard/DashboardActivity.kt"), "w") as f:
    f.write(dashboard_kt)


# NeedDetailsActivity.kt
details_kt = """package com.shaalevikas.ui.needs

import android.content.Intent
import android.os.Bundle
import android.view.LayoutInflater
import android.widget.Toast
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import com.bumptech.glide.Glide
import com.google.android.material.textfield.TextInputEditText
import com.google.firebase.auth.FirebaseAuth
import com.shaalevikas.R
import com.shaalevikas.data.repositories.NeedsRepository
import com.shaalevikas.databinding.ActivityNeedDetailsBinding
import com.shaalevikas.ui.auth.LoginActivity
import kotlinx.coroutines.launch

class NeedDetailsActivity : AppCompatActivity() {

    private lateinit var binding: ActivityNeedDetailsBinding
    private val repository = NeedsRepository()
    private val auth = FirebaseAuth.getInstance()
    private var currentNeedId: String = ""

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityNeedDetailsBinding.inflate(layoutInflater)
        setContentView(binding.root)

        currentNeedId = intent.getStringExtra("EXTRA_ID") ?: ""
        val title = intent.getStringExtra("EXTRA_TITLE") ?: "Unknown Need"
        val desc = intent.getStringExtra("EXTRA_DESC") ?: "No description provided."
        val imageUrl = intent.getStringExtra("EXTRA_IMAGE_URL") ?: ""
        val cost = intent.getDoubleExtra("EXTRA_COST", 0.0)
        val pledged = intent.getDoubleExtra("EXTRA_PLEDGED", 0.0)

        binding.tvDetailTitle.text = title
        binding.tvDetailDesc.text = desc
        
        binding.tvFundingStatus.text = "₹${pledged.toInt()} / ₹${cost.toInt()} Pledged"
        binding.pbFundingProgress.progress = if (cost > 0) ((pledged / cost) * 100).toInt() else 0

        if (imageUrl.isNotEmpty()) {
            Glide.with(this).load(imageUrl).into(binding.ivDetailImage)
        }

        binding.toolbarDetail.title = title
        setSupportActionBar(binding.toolbarDetail)
        supportActionBar?.setDisplayHomeAsUpEnabled(true)

        binding.fabPledge.setOnClickListener {
            if (auth.currentUser == null) {
                Toast.makeText(this, "Please login to make a pledge.", Toast.LENGTH_SHORT).show()
                startActivity(Intent(this, LoginActivity::class.java))
            } else {
                showPledgeDialog()
            }
        }
    }

    private fun showPledgeDialog() {
        val dialogView = LayoutInflater.from(this).inflate(R.layout.dialog_pledge, null)
        val etAmount = dialogView.findViewById<TextInputEditText>(R.id.etPledgeAmount)

        AlertDialog.Builder(this)
            .setView(dialogView)
            .setPositiveButton("Submit Pledge") { dialog, _ ->
                val amountStr = etAmount.text.toString()
                if (amountStr.isNotEmpty()) {
                    val amount = amountStr.toDoubleOrNull()
                    if (amount != null && amount > 0) {
                        submitPledgeToFirestore(amount)
                    } else {
                        Toast.makeText(this, "Invalid amount", Toast.LENGTH_SHORT).show()
                    }
                }
                dialog.dismiss()
            }
            .setNegativeButton("Cancel") { dialog, _ ->
                dialog.dismiss()
            }
            .show()
    }

    private fun submitPledgeToFirestore(amount: Double) {
        val user = auth.currentUser
        val phone = user?.phoneNumber ?: "Unknown"
        val name = "Alumni Member" // In a real app, fetch from user profile

        binding.fabPledge.isEnabled = false // prevent double click
        
        lifecycleScope.launch {
            val success = repository.submitPledge(currentNeedId, amount, name, phone)
            if (success) {
                Toast.makeText(this@NeedDetailsActivity, "Pledge submitted successfully! Thank you.", Toast.LENGTH_LONG).show()
                // Ideally, update the UI progress bar here or let Firestore Snapshot listener do it.
            } else {
                Toast.makeText(this@NeedDetailsActivity, "Failed to submit pledge. Try again.", Toast.LENGTH_SHORT).show()
            }
            binding.fabPledge.isEnabled = true
        }
    }

    override fun onSupportNavigateUp(): Boolean {
        onBackPressedDispatcher.onBackPressed()
        return true
    }
}
"""
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/ui/needs/NeedDetailsActivity.kt"), "w") as f:
    f.write(details_kt)

print("Phase 4 Pledge Logic scaffolding complete!")
