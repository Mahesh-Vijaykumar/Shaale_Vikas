package com.shaalevikas.ui.dashboard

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
