<template>
  <div id="app">
    <header class="app-header">
      <h1>pantry</h1>
      <p class="app-subtitle">whats in the pantry?</p>
    </header>
    
    <main class="app-main">
      <!-- Navigation Tabs -->
      <div class="tab-navigation">
        <button 
          @click="activeTab = 'inventory'" 
          :class="{ active: activeTab === 'inventory' }"
          class="tab-btn"
        >
          📋 View Inventory
        </button>
        <button 
          @click="activeTab = 'lookup'" 
          :class="{ active: activeTab === 'lookup' }"
          class="tab-btn"
        >
          🔍 Add by UPC
        </button>
        <button 
          @click="activeTab = 'manual'" 
          :class="{ active: activeTab === 'manual' }"
          class="tab-btn"
        >
          ✏️ Manual Entry
        </button>
      </div>

      <!-- Tab Content -->
      <div class="tab-content">
        <CallDatabase 
          v-if="activeTab === 'inventory'" 
          ref="inventory"
        />
        
        <ProductLookup 
          v-if="activeTab === 'lookup'" 
          @itemAdded="onItemAdded"
        />
        
        <ManualEntry 
          v-if="activeTab === 'manual'" 
          @itemAdded="onItemAdded"
        />
      </div>
    </main>
    
    <footer class="app-footer">
      <p>💡 <strong>Tips:</strong> Use the UPC scanner for quick entry, or add items manually if needed.</p>
    </footer>
  </div>
</template>

<script>
import CallDatabase from './components/CallDatabase.vue';
import ProductLookup from './components/ProductLookup.vue';
import ManualEntry from './components/ManualEntry.vue';

export default {
  name: 'App',
  components: {
    CallDatabase,
    ProductLookup,
    ManualEntry
  },
  data() {
    return {
      activeTab: 'inventory'
    };
  },
  methods: {
    onItemAdded() {
      // Refresh inventory when an item is added
      if (this.$refs.inventory) {
        this.$refs.inventory.refreshInventory();
      }
      // Switch to inventory tab to show the added item
      this.activeTab = 'inventory';
    }
  }
}
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  color: #2c3e50;
  min-height: 100vh;
  background-color: #ecf0f1;
}

.app-header {
  background: linear-gradient(135deg, #3498db, #2c3e50);
  color: white;
  padding: 30px 20px;
  text-align: center;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.app-header h1 {
  margin: 0;
  font-size: 2.5rem;
  font-weight: bold;
}

.app-subtitle {
  margin: 10px 0 0 0;
  font-size: 1.1rem;
  opacity: 0.9;
}

.app-main {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.tab-navigation {
  display: flex;
  justify-content: center;
  gap: 10px;
  margin-bottom: 30px;
  flex-wrap: wrap;
}

.tab-btn {
  padding: 12px 24px;
  border: 2px solid #3498db;
  background-color: white;
  color: #3498db;
  border-radius: 25px;
  cursor: pointer;
  font-size: 16px;
  font-weight: bold;
  transition: all 0.3s ease;
}

.tab-btn:hover {
  background-color: #3498db;
  color: white;
}

.tab-btn.active {
  background-color: #3498db;
  color: white;
  box-shadow: 0 4px 8px rgba(52, 152, 219, 0.3);
}

.tab-content {
  min-height: 400px;
}

.app-footer {
  background-color: #34495e;
  color: white;
  text-align: center;
  padding: 20px;
  margin-top: 50px;
}

.app-footer p {
  margin: 0;
  font-size: 16px;
}

/* Responsive Design */
@media (max-width: 768px) {
  .app-header h1 {
    font-size: 2rem;
  }
  
  .tab-navigation {
    flex-direction: column;
    align-items: center;
  }
  
  .tab-btn {
    width: 200px;
  }
  
  .app-main {
    padding: 10px;
  }
}
</style>
