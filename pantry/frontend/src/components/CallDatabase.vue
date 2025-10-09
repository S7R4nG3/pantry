<template>
  <div class="inventory-display">
    <h3>Recent Pantry Items</h3>

    <div v-if="!loading && !error && items.length > 0" class="controls">
      <div class="search-control">
        <label for="search-input">Search:</label>
        <input
          id="search-input"
          v-model="searchQuery"
          type="text"
          placeholder="Search by name or brand..."
          class="search-input"
        />
        <span v-if="searchQuery" class="clear-search" @click="searchQuery = ''">✕</span>
      </div>
      <div class="sort-control">
        <label for="sort-select">Sort by:</label>
        <select id="sort-select" v-model="sortBy" @change="sortItems" class="sort-select">
          <option value="scan_date">Date Added (Default)</option>
          <option value="name">Name (A-Z)</option>
          <option value="brand">Brand (A-Z)</option>
          <option value="expiration_date">Expiration Date</option>
        </select>
      </div>
    </div>

    <div v-if="loading" class="loading">Loading inventory...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else-if="items.length === 0" class="empty">No items in pantry yet.</div>
    <div v-else-if="filteredItems.length === 0" class="empty">
      No items match your search. Try a different search term.
    </div>
    <div v-else class="items-list">
      <div v-for="item in filteredItems" :key="item.gtin" class="item-row">
        <div class="item-info">
          <div class="item-main">
            <h4 class="item-name">{{ item.name }}</h4>
            <span class="item-brand">{{ item.brand }}</span>
          </div>
          <div class="item-details">
            <span class="detail-item">UPC: {{ item.gtin }}</span>
            <span class="detail-item">Added: {{ formatDate(item.scan_date) }}</span>
            <span v-if="item.expiration_date" class="detail-item expiration">
              Expires: {{ formatDate(item.expiration_date) }}
            </span>
          </div>
        </div>
        <button @click="deleteItem(item)" class="delete-btn">Delete</button>
      </div>
    </div>
    <button @click="refreshInventory" class="refresh-btn">Refresh</button>
  </div>
</template>

<script>
import axios from 'axios'

export default {
    name: "CallDatabase",
    data() {
        return {
            items: [],
            loading: false,
            error: null,
            sortBy: 'scan_date',
            searchQuery: ''
        };
    },
    computed: {
        filteredItems() {
            if (!this.searchQuery.trim()) {
                return this.items;
            }

            const query = this.searchQuery.toLowerCase().trim();
            return this.items.filter(item => {
                const name = (item.name || '').toLowerCase();
                const brand = (item.brand || '').toLowerCase();
                return name.includes(query) || brand.includes(query);
            });
        }
    },
    mounted() {
        this.loadInventory();
    },
    methods: {
        async loadInventory() {
            this.loading = true;
            this.error = null;
            try {
                const response = await axios.get('http://localhost:8000/');
                this.items = response.data || [];
                this.sortItems(); // Sort items after loading
            } catch (error) {
                console.error('Error fetching inventory:', error);
                this.error = 'Failed to load inventory. Make sure the backend server is running.';
            } finally {
                this.loading = false;
            }
        },
        async refreshInventory() {
            await this.loadInventory();
        },
        async deleteItem(item) {
            if (!confirm(`Are you sure you want to delete "${item.name}"?`)) {
                return;
            }
            try {
                await axios.delete(`http://localhost:8000/delete/${item.gtin}`);
                // Remove item from local array for immediate UI update
                this.items = this.items.filter(i => i.gtin !== item.gtin);
            } catch (error) {
                console.error('Error deleting item:', error);
                this.error = 'Failed to delete item. Please try again.';
                setTimeout(() => this.error = null, 3000);
            }
        },
        formatDate(dateString) {
            if (!dateString) return 'N/A';
            return new Date(dateString).toLocaleDateString();
        },
        sortItems() {
            const sortFunctions = {
                name: (a, b) => (a.name || '').localeCompare(b.name || ''),
                brand: (a, b) => (a.brand || '').localeCompare(b.brand || ''),
                scan_date: (a, b) => {
                    const dateA = new Date(a.scan_date || 0);
                    const dateB = new Date(b.scan_date || 0);
                    return dateB - dateA; // Most recent first
                },
                expiration_date: (a, b) => {
                    // Handle null/undefined expiration dates - put them at the end
                    if (!a.expiration_date && !b.expiration_date) return 0;
                    if (!a.expiration_date) return 1;
                    if (!b.expiration_date) return -1;
                    const dateA = new Date(a.expiration_date);
                    const dateB = new Date(b.expiration_date);
                    return dateA - dateB; // Soonest expiration first
                }
            };

            const sortFn = sortFunctions[this.sortBy];
            if (sortFn) {
                this.items.sort(sortFn);
            }
        }
    }
};
</script>

<style scoped>
.inventory-display {
    max-width: 800px;
    margin: 0 auto;
    padding: 20px;
}

.controls {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
    padding: 15px;
    background-color: white;
    border-radius: 8px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    gap: 20px;
    flex-wrap: wrap;
}

.search-control {
    display: flex;
    align-items: center;
    gap: 10px;
    flex: 1;
    min-width: 250px;
    position: relative;
}

.search-control label {
    font-weight: bold;
    color: #2c3e50;
}

.search-input {
    flex: 1;
    padding: 8px 32px 8px 12px;
    border: 2px solid #3498db;
    border-radius: 5px;
    background-color: white;
    color: #2c3e50;
    font-size: 14px;
    outline: none;
    transition: all 0.3s ease;
}

.search-input:focus {
    border-color: #2980b9;
    box-shadow: 0 0 5px rgba(52, 152, 219, 0.3);
}

.search-input::placeholder {
    color: #999;
}

.clear-search {
    position: absolute;
    right: 10px;
    cursor: pointer;
    color: #999;
    font-size: 18px;
    font-weight: bold;
    transition: color 0.2s ease;
}

.clear-search:hover {
    color: #e74c3c;
}

.sort-control {
    display: flex;
    align-items: center;
    gap: 10px;
}

.sort-control label {
    font-weight: bold;
    color: #2c3e50;
}

.sort-select {
    padding: 8px 12px;
    border: 2px solid #3498db;
    border-radius: 5px;
    background-color: white;
    color: #2c3e50;
    font-size: 14px;
    cursor: pointer;
    outline: none;
    transition: all 0.3s ease;
}

.sort-select:hover {
    border-color: #2980b9;
}

.sort-select:focus {
    border-color: #2980b9;
    box-shadow: 0 0 5px rgba(52, 152, 219, 0.3);
}

.loading, .error, .empty {
    text-align: center;
    padding: 20px;
    font-size: 16px;
}

.error {
    color: #e74c3c;
    background-color: #fdf2f2;
    border: 1px solid #fecaca;
    border-radius: 8px;
}

.items-list {
    margin-bottom: 20px;
}

.item-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 20px;
    background-color: white;
    border: 1px solid #e0e0e0;
    border-radius: 8px;
    margin-bottom: 10px;
    transition: all 0.2s ease;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}

.item-row:hover {
    box-shadow: 0 3px 8px rgba(0,0,0,0.12);
    border-color: #3498db;
}

.item-info {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.item-main {
    display: flex;
    align-items: baseline;
    gap: 15px;
    flex-wrap: wrap;
}

.item-name {
    margin: 0;
    color: #2c3e50;
    font-size: 18px;
    font-weight: 600;
}

.item-brand {
    color: #3498db;
    font-weight: 600;
    font-size: 14px;
}

.item-details {
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
}

.detail-item {
    font-size: 13px;
    color: #666;
}

.detail-item.expiration {
    color: #e67e22;
    font-weight: 500;
}

.refresh-btn {
    background-color: #3498db;
    color: white;
    border: none;
    padding: 10px 20px;
    border-radius: 5px;
    cursor: pointer;
    font-size: 16px;
}

.refresh-btn:hover {
    background-color: #2980b9;
}

.delete-btn {
    background-color: #e74c3c;
    color: white;
    border: none;
    padding: 8px 20px;
    border-radius: 5px;
    cursor: pointer;
    font-size: 14px;
    font-weight: 500;
    transition: all 0.2s ease;
    white-space: nowrap;
}

.delete-btn:hover {
    background-color: #c0392b;
    transform: translateY(-1px);
    box-shadow: 0 2px 5px rgba(231, 76, 60, 0.3);
}

/* Responsive adjustments */
@media (max-width: 768px) {
    .item-row {
        flex-direction: column;
        align-items: flex-start;
        gap: 15px;
    }

    .delete-btn {
        width: 100%;
    }

    .item-details {
        flex-direction: column;
        gap: 5px;
    }
}
</style>