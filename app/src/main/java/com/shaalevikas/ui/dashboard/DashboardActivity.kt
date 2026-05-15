package com.shaalevikas.ui.dashboard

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
            .addSnapshotListener { snapshot, error ->
                if (error != null) {
                    Toast.makeText(this, "Error loading dashboard: ${error.message}", Toast.LENGTH_LONG).show()
                    return@addSnapshotListener
                }
                
                if (snapshot != null) {
                    val needsList = snapshot.toObjects(MicroNeed::class.java)
                    // Filter and sort locally to avoid Firestore boolean mapping and Composite Index issues
                    val activeNeeds = needsList.filter { !it.isFulfilled }
                        .sortedByDescending { it.timestamp }
                    adapter.updateData(activeNeeds)
                }
            }
    }
}
