package com.shaalevikas.ui.needs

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
