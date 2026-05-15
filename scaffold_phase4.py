import os

base_dir = "/home/zoro/android app"

# activity_need_details.xml
details_xml = """<?xml version="1.0" encoding="utf-8"?>
<androidx.coordinatorlayout.widget.CoordinatorLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".ui.needs.NeedDetailsActivity">

    <com.google.android.material.appbar.AppBarLayout
        android:layout_width="match_parent"
        android:layout_height="250dp"
        android:theme="@style/ThemeOverlay.AppCompat.Dark.ActionBar">

        <com.google.android.material.appbar.CollapsingToolbarLayout
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            app:contentScrim="?attr/colorPrimary"
            app:layout_scrollFlags="scroll|exitUntilCollapsed">

            <ImageView
                android:id="@+id/ivDetailImage"
                android:layout_width="match_parent"
                android:layout_height="match_parent"
                android:scaleType="centerCrop"
                android:background="#E0E0E0"
                app:layout_collapseMode="parallax" />

            <androidx.appcompat.widget.Toolbar
                android:id="@+id/toolbarDetail"
                android:layout_width="match_parent"
                android:layout_height="?attr/actionBarSize"
                app:layout_collapseMode="pin" />

        </com.google.android.material.appbar.CollapsingToolbarLayout>
    </com.google.android.material.appbar.AppBarLayout>

    <androidx.core.widget.NestedScrollView
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        app:layout_behavior="@string/appbar_scrolling_view_behavior">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:padding="16dp">

            <TextView
                android:id="@+id/tvDetailTitle"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:textSize="24sp"
                android:textStyle="bold"
                tools:text="Computer Lab Renovation" />

            <TextView
                android:id="@+id/tvDetailDesc"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:textSize="16sp"
                tools:text="Full description of the need goes here..." />

            <TextView
                android:id="@+id/tvFundingStatus"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="24dp"
                android:textSize="18sp"
                android:textStyle="bold"
                tools:text="₹45,000 / ₹150,000" />

            <ProgressBar
                android:id="@+id/pbFundingProgress"
                style="?android:attr/progressBarStyleHorizontal"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                tools:progress="30" />

            <!-- Donor Hall of Fame section could go here -->
            <TextView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="32dp"
                android:text="Donor Hall of Fame"
                android:textSize="20sp"
                android:textStyle="bold" />

            <androidx.recyclerview.widget.RecyclerView
                android:id="@+id/rvDonors"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp" />

        </LinearLayout>
    </androidx.core.widget.NestedScrollView>

    <com.google.android.material.floatingactionbutton.ExtendedFloatingActionButton
        android:id="@+id/fabPledge"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="bottom|end"
        android:layout_margin="16dp"
        android:text="Pledge"
        app:icon="@android:drawable/ic_menu_add" />

</androidx.coordinatorlayout.widget.CoordinatorLayout>
"""
with open(os.path.join(base_dir, "app/src/main/res/layout/activity_need_details.xml"), "w") as f:
    f.write(details_xml)

# NeedDetailsActivity.kt
details_kt = """package com.shaalevikas.ui.needs

import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.bumptech.glide.Glide
import com.shaalevikas.databinding.ActivityNeedDetailsBinding

class NeedDetailsActivity : AppCompatActivity() {

    private lateinit var binding: ActivityNeedDetailsBinding

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityNeedDetailsBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Mock data receiving from intent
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
            // TODO: Show Pledge Dialog and handle Firebase Authentication if needed
            Toast.makeText(this, "Opening Pledge Dialog for $title", Toast.LENGTH_SHORT).show()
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

print("Phase 4 Details Activity scaffolding complete!")
