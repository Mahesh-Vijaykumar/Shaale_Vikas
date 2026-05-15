import os

base_dir = "/home/zoro/android app"

# 1. activity_login.xml
login_xml = """<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout 
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:padding="24dp">

    <TextView
        android:id="@+id/tvLoginTitle"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Shaale-Vikas Login"
        android:textSize="28sp"
        android:textStyle="bold"
        android:textColor="@color/primary"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        android:layout_marginTop="48dp" />

    <com.google.android.material.textfield.TextInputLayout
        android:id="@+id/tilPhone"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Mobile Number"
        android:layout_marginTop="32dp"
        app:layout_constraintTop_toBottomOf="@id/tvLoginTitle">

        <com.google.android.material.textfield.TextInputEditText
            android:id="@+id/etPhone"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:inputType="phone" />
    </com.google.android.material.textfield.TextInputLayout>

    <Button
        android:id="@+id/btnSendOtp"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Send OTP"
        android:layout_marginTop="24dp"
        app:layout_constraintTop_toBottomOf="@id/tilPhone" />

    <com.google.android.material.textfield.TextInputLayout
        android:id="@+id/tilOtp"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Enter OTP"
        android:layout_marginTop="16dp"
        app:layout_constraintTop_toBottomOf="@id/btnSendOtp"
        android:visibility="gone">

        <com.google.android.material.textfield.TextInputEditText
            android:id="@+id/etOtp"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:inputType="number" />
    </com.google.android.material.textfield.TextInputLayout>

    <Button
        android:id="@+id/btnVerifyOtp"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Verify &amp; Login"
        android:layout_marginTop="16dp"
        app:layout_constraintTop_toBottomOf="@id/tilOtp"
        android:visibility="gone" />

    <ProgressBar
        android:id="@+id/progressBar"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:visibility="gone"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintEnd_toEndOf="parent" />

</androidx.constraintlayout.widget.ConstraintLayout>
"""
with open(os.path.join(base_dir, "app/src/main/res/layout/activity_login.xml"), "w") as f:
    f.write(login_xml)

# 2. LoginActivity.kt
login_kt = """package com.shaalevikas.ui.auth

import android.content.Intent
import android.os.Bundle
import android.view.View
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.google.firebase.auth.FirebaseAuth
import com.shaalevikas.databinding.ActivityLoginBinding
import com.shaalevikas.ui.dashboard.DashboardActivity

class LoginActivity : AppCompatActivity() {

    private lateinit binding: ActivityLoginBinding
    private lateinit var auth: FirebaseAuth

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // Since view binding is enabled
        binding = ActivityLoginBinding.inflate(layoutInflater)
        setContentView(binding.root)

        auth = FirebaseAuth.getInstance()

        // If user is already logged in, go to Dashboard
        if (auth.currentUser != null) {
            navigateToDashboard()
        }

        binding.btnSendOtp.setOnClickListener {
            val phone = binding.etPhone.text.toString().trim()
            if (phone.isNotEmpty()) {
                // TODO: Implement actual Firebase OTP sending via PhoneAuthProvider
                Toast.makeText(this, "OTP Sent (Simulated)", Toast.LENGTH_SHORT).show()
                binding.tilOtp.visibility = View.VISIBLE
                binding.btnVerifyOtp.visibility = View.VISIBLE
            } else {
                binding.tilPhone.error = "Enter a valid mobile number"
            }
        }

        binding.btnVerifyOtp.setOnClickListener {
            // TODO: Implement actual Firebase OTP verification
            Toast.makeText(this, "Login Successful (Simulated)", Toast.LENGTH_SHORT).show()
            navigateToDashboard()
        }
    }

    private fun navigateToDashboard() {
        startActivity(Intent(this, DashboardActivity::class.java))
        finish()
    }
}
"""
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/ui/auth/LoginActivity.kt"), "w") as f:
    f.write(login_kt.replace("lateinit binding", "lateinit var binding"))

# 3. item_micro_need.xml
item_need_xml = """<?xml version="1.0" encoding="utf-8"?>
<com.google.android.material.card.MaterialCardView
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_margin="8dp"
    app:cardCornerRadius="12dp"
    app:cardElevation="4dp">

    <androidx.constraintlayout.widget.ConstraintLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:padding="16dp">

        <ImageView
            android:id="@+id/ivNeedImage"
            android:layout_width="0dp"
            android:layout_height="180dp"
            android:scaleType="centerCrop"
            android:background="#E0E0E0"
            app:layout_constraintTop_toTopOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintEnd_toEndOf="parent" />

        <TextView
            android:id="@+id/tvTitle"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginTop="12dp"
            tools:text="Computer Lab Renovation"
            android:textSize="20sp"
            android:textStyle="bold"
            app:layout_constraintTop_toBottomOf="@id/ivNeedImage"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintEnd_toEndOf="parent" />

        <TextView
            android:id="@+id/tvDescription"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            tools:text="We need to upgrade our old desktop computers..."
            android:maxLines="2"
            android:ellipsize="end"
            app:layout_constraintTop_toBottomOf="@id/tvTitle"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintEnd_toEndOf="parent" />

        <TextView
            android:id="@+id/tvFundingStatus"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="16dp"
            tools:text="₹15,000 / ₹50,000 Pledged"
            android:textStyle="bold"
            app:layout_constraintTop_toBottomOf="@id/tvDescription"
            app:layout_constraintStart_toStartOf="parent" />

        <ProgressBar
            android:id="@+id/pbFundingProgress"
            style="?android:attr/progressBarStyleHorizontal"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            tools:progress="30"
            app:layout_constraintTop_toBottomOf="@id/tvFundingStatus"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintEnd_toEndOf="parent" />

        <Button
            android:id="@+id/btnPledge"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginTop="16dp"
            android:text="Pledge Support"
            app:layout_constraintTop_toBottomOf="@id/pbFundingProgress"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintEnd_toEndOf="parent" />

    </androidx.constraintlayout.widget.ConstraintLayout>
</com.google.android.material.card.MaterialCardView>
"""
with open(os.path.join(base_dir, "app/src/main/res/layout/item_micro_need.xml"), "w") as f:
    f.write(item_need_xml)

# 4. Update activity_dashboard.xml
dashboard_xml = """<?xml version="1.0" encoding="utf-8"?>
<androidx.coordinatorlayout.widget.CoordinatorLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".ui.dashboard.DashboardActivity">

    <com.google.android.material.appbar.AppBarLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content">

        <androidx.appcompat.widget.Toolbar
            android:id="@+id/toolbar"
            android:layout_width="match_parent"
            android:layout_height="?attr/actionBarSize"
            android:background="?attr/colorPrimary"
            app:title="Shaale-Vikas Dashboard"
            app:titleTextColor="@color/white" />
    </com.google.android.material.appbar.AppBarLayout>

    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/rvNeeds"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:clipToPadding="false"
        android:padding="8dp"
        app:layout_behavior="@string/appbar_scrolling_view_behavior"
        tools:listitem="@layout/item_micro_need" />

    <com.google.android.material.floatingactionbutton.FloatingActionButton
        android:id="@+id/fabAddNeed"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="bottom|end"
        android:layout_margin="16dp"
        android:contentDescription="Add New Need"
        app:srcCompat="@android:drawable/ic_input_add" />

</androidx.coordinatorlayout.widget.CoordinatorLayout>
"""
with open(os.path.join(base_dir, "app/src/main/res/layout/activity_dashboard.xml"), "w") as f:
    f.write(dashboard_xml)

# 5. NeedsAdapter.kt
adapter_kt = """package com.shaalevikas.ui.dashboard

import android.view.LayoutInflater
import android.view.ViewGroup
import androidx.recyclerview.widget.RecyclerView
import com.bumptech.glide.Glide
import com.shaalevikas.data.models.MicroNeed
import com.shaalevikas.databinding.ItemMicroNeedBinding

class NeedsAdapter(
    private var needs: List<MicroNeed>,
    private val onPledgeClick: (MicroNeed) -> Unit
) : RecyclerView.Adapter<NeedsAdapter.NeedViewHolder>() {

    inner class NeedViewHolder(val binding: ItemMicroNeedBinding) : RecyclerView.ViewHolder(binding.root) {
        fun bind(need: MicroNeed) {
            binding.tvTitle.text = need.title
            binding.tvDescription.text = need.description
            
            // Calculate progress
            val progress = if (need.costEstimate > 0) ((need.pledgedAmount / need.costEstimate) * 100).toInt() else 0
            binding.pbFundingProgress.progress = progress
            
            binding.tvFundingStatus.text = "₹${need.pledgedAmount.toInt()} / ₹${need.costEstimate.toInt()} Pledged"

            if (need.imageUrl.isNotEmpty()) {
                Glide.with(binding.root.context)
                    .load(need.imageUrl)
                    .centerCrop()
                    .into(binding.ivNeedImage)
            }

            binding.btnPledge.setOnClickListener {
                onPledgeClick(need)
            }
        }
    }

    override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): NeedViewHolder {
        val binding = ItemMicroNeedBinding.inflate(LayoutInflater.from(parent.context), parent, false)
        return NeedViewHolder(binding)
    }

    override fun onBindViewHolder(holder: NeedViewHolder, position: Int) {
        holder.bind(needs[position])
    }

    override fun getItemCount(): Int = needs.size

    fun updateData(newNeeds: List<MicroNeed>) {
        needs = newNeeds
        notifyDataSetChanged()
    }
}
"""
with open(os.path.join(base_dir, "app/src/main/java/com/shaalevikas/ui/dashboard/NeedsAdapter.kt"), "w") as f:
    f.write(adapter_kt)

# 6. Update DashboardActivity.kt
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
            // TODO: Navigate to Pledge/Need Details Activity
            Toast.makeText(this, "Pledge clicked for: ${need.title}", Toast.LENGTH_SHORT).show()
        }
        binding.rvNeeds.layoutManager = LinearLayoutManager(this)
        binding.rvNeeds.adapter = adapter
    }

    private fun loadMockData() {
        // Mocking some data for visual demonstration
        val mockNeeds = listOf(
            MicroNeed(
                id = "1",
                title = "Computer Lab Renovation",
                description = "We need to upgrade our old desktop computers to support modern coding curriculum for 8th-10th graders.",
                costEstimate = 150000.0,
                pledgedAmount = 45000.0,
                imageUrl = "https://example.com/computer_lab.jpg"
            ),
            MicroNeed(
                id = "2",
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

print("Phase 2 & 3 scaffolding complete!")
