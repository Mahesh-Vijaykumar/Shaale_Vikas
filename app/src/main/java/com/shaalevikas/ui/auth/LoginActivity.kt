package com.shaalevikas.ui.auth

import android.content.Intent
import android.os.Bundle
import android.view.View
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.google.firebase.auth.FirebaseAuth
import com.shaalevikas.databinding.ActivityLoginBinding
import com.shaalevikas.ui.dashboard.DashboardActivity

class LoginActivity : AppCompatActivity() {

    private lateinit var binding: ActivityLoginBinding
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
