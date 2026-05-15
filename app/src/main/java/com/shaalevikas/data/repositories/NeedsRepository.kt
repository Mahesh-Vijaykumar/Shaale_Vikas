package com.shaalevikas.data.repositories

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

    suspend fun addNeed(need: MicroNeed): String {
        return try {
            kotlinx.coroutines.withTimeout(5000) {
                val documentRef = needsCollection.document()
                val newNeed = need.copy(id = documentRef.id)
                documentRef.set(newNeed).await()
            }
            "Success"
        } catch (e: kotlinx.coroutines.TimeoutCancellationException) {
            "Request timed out. Check your internet connection and verify Firestore Database is created."
        } catch (e: Exception) {
            android.util.Log.e("Firestore", "Error adding need", e)
            e.message ?: "Unknown error"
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

                val costEstimate = needSnapshot.getDouble("costEstimate") ?: 0.0
                val isFulfilled = newPledged >= costEstimate

                // Update need doc
                transaction.update(needRef, "pledgedAmount", newPledged)
                if (isFulfilled) {
                    transaction.update(needRef, "isFulfilled", true)
                }
                // Save pledge doc
                transaction.set(pledgeRef, pledge)
            }.await()
            true
        } catch (e: Exception) {
            false
        }
    }
}
