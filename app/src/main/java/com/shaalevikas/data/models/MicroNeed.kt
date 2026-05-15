package com.shaalevikas.data.models

data class MicroNeed(
    val id: String = "",
    val title: String = "",
    val description: String = "",
    val costEstimate: Double = 0.0,
    val pledgedAmount: Double = 0.0,
    val imageUrl: String = "",
    val isFulfilled: Boolean = false,
    val timestamp: Long = System.currentTimeMillis()
)
