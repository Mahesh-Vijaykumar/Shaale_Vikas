package com.shaalevikas.ui.admin

import android.os.Bundle
import android.view.View
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import com.shaalevikas.core.GenAIAssistant
import com.shaalevikas.data.models.MicroNeed
import com.shaalevikas.data.repositories.NeedsRepository
import com.shaalevikas.databinding.ActivityCreateNeedBinding
import android.net.Uri
import androidx.activity.result.contract.ActivityResultContracts
import com.google.firebase.storage.FirebaseStorage
import kotlinx.coroutines.tasks.await
import java.util.UUID
import kotlinx.coroutines.launch

class CreateNeedActivity : AppCompatActivity() {

    private lateinit var binding: ActivityCreateNeedBinding
    private val repository = NeedsRepository()
    private val genAIAssistant = GenAIAssistant()
    private var selectedImageUri: Uri? = null

    private val pickImageLauncher = registerForActivityResult(ActivityResultContracts.GetContent()) { uri: Uri? ->
        if (uri != null) {
            selectedImageUri = uri
            Toast.makeText(this, "Image selected!", Toast.LENGTH_SHORT).show()
        }
    }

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
            pickImageLauncher.launch("image/*")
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

        binding.btnSubmit.isEnabled = false
        lifecycleScope.launch {
            var finalImageUrl = "https://example.com/placeholder.jpg"
            val uri = selectedImageUri
            if (uri != null) {
                try {
                    Toast.makeText(this@CreateNeedActivity, "Uploading photo...", Toast.LENGTH_SHORT).show()
                    val storageRef = FirebaseStorage.getInstance().reference
                        .child("needs_images/${UUID.randomUUID()}.jpg")
                    storageRef.putFile(uri).await()
                    finalImageUrl = storageRef.downloadUrl.await().toString()
                } catch (e: Exception) {
                    Toast.makeText(this@CreateNeedActivity, "Photo upload failed: ${e.message}", Toast.LENGTH_SHORT).show()
                    binding.btnSubmit.isEnabled = true
                    return@launch
                }
            }

            val newNeed = MicroNeed(
                title = title,
                description = desc,
                costEstimate = cost,
                imageUrl = finalImageUrl
            )

            val result = repository.addNeed(newNeed)
            if (result == "Success") {
                Toast.makeText(this@CreateNeedActivity, "Micro-Need published successfully!", Toast.LENGTH_SHORT).show()
                finish()
            } else {
                Toast.makeText(this@CreateNeedActivity, "Failed: $result", Toast.LENGTH_LONG).show()
                binding.btnSubmit.isEnabled = true
            }
        }
    }

    override fun onSupportNavigateUp(): Boolean {
        onBackPressedDispatcher.onBackPressed()
        return true
    }
}
