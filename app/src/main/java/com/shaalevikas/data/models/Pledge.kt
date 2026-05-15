package com.shaalevikas.data.models

data class Pledge(
    val id: String = "",
    val needId: String = "",
    val donorName: String = "",
    val donorMobile: String = "",
    val amount: Double = 0.0,
    val timestamp: Long = System.currentTimeMillis()
)
