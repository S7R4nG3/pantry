<template>
  <div class="product-lookup">
    <h3>Add Item to Pantry</h3>
    
    <div class="lookup-section">
      <h4>1. Look up product by UPC</h4>
      <div class="input-group">
        <input 
          v-model="upc" 
          type="text" 
          placeholder="Enter UPC/Barcode" 
          class="upc-input"
          @keyup.enter="lookupProduct"
        >
        <button @click="lookupProduct" :disabled="!upc || lookupLoading" class="lookup-btn">
          {{ lookupLoading ? 'Looking up...' : 'Lookup' }}
        </button>
      </div>
    </div>

    <div v-if="lookupError" class="error">{{ lookupError }}</div>
    
    <div v-if="productInfo" class="product-info">
      <h4>2. Product Information</h4>
      <div class="product-details">
        <p><strong>Name:</strong> {{ productInfo.name }}</p>
        <p><strong>Brand:</strong> {{ productInfo.brand }}</p>
        <p><strong>UPC:</strong> {{ productInfo.gtin }}</p>
      </div>
      
      <div class="expiration-section">
        <label for="expiration-date">Expiration Date (optional):</label>
        <input 
          id="expiration-date"
          v-model="expirationDate" 
          type="date" 
          class="date-input"
        >
      </div>
      
      <button @click="addToPantry" :disabled="addLoading" class="add-btn">
        {{ addLoading ? 'Adding...' : 'Add to Pantry' }}
      </button>
    </div>

    <div v-if="addSuccess" class="success">
      Item successfully added to pantry!
    </div>
    
    <div v-if="addError" class="error">{{ addError }}</div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: "ProductLookup",
  data() {
    return {
      upc: '',
      productInfo: null,
      expirationDate: '',
      lookupLoading: false,
      addLoading: false,
      lookupError: null,
      addError: null,
      addSuccess: false
    };
  },
  methods: {
    async lookupProduct() {
      if (!this.upc.trim()) return;

      this.lookupLoading = true;
      this.lookupError = null;
      this.productInfo = null;
      this.addSuccess = false;
      this.addError = null;

      try {
        const response = await axios.get(`http://localhost:8000/lookup/${this.upc}`);

        // Check if the response is null or empty
        if (!response.data || response.data === null) {
          this.lookupError = `Product with UPC "${this.upc}" not found in the database. Please check the UPC code or try manual entry.`;
        } else {
          this.productInfo = response.data;
        }
      } catch (error) {
        console.error('Error looking up product:', error);

        // Handle specific error cases
        if (error.response && error.response.status === 404) {
          this.lookupError = `Product with UPC "${this.upc}" not found in the database. Please check the UPC code or try manual entry.`;
        } else if (error.response && error.response.status >= 500) {
          this.lookupError = 'The lookup service is currently unavailable. Please try again later or use manual entry.';
        } else {
          this.lookupError = 'Product not found or lookup service unavailable. Please try again or use manual entry.';
        }
      } finally {
        this.lookupLoading = false;
      }
    },
    
    async addToPantry() {
      if (!this.productInfo) return;
      
      this.addLoading = true;
      this.addError = null;
      this.addSuccess = false;
      
      try {
        const url = this.expirationDate
          ? `http://localhost:8000/insert/${this.upc}?expiration_date=${this.expirationDate}`
          : `http://localhost:8000/insert/${this.upc}`;

        await axios.post(url);
        this.addSuccess = true;
        this.$emit('itemAdded'); // Notify parent component to refresh inventory
        
        // Reset form
        setTimeout(() => {
          this.resetForm();
        }, 2000);
        
      } catch (error) {
        console.error('Error adding to pantry:', error);
        if (error.response && error.response.status === 409) {
          this.addError = error.response.data.detail || 'This item already exists in your pantry.';
        } else {
          this.addError = 'Failed to add item to pantry.';
        }
      } finally {
        this.addLoading = false;
      }
    },
    
    resetForm() {
      this.upc = '';
      this.productInfo = null;
      this.expirationDate = '';
      this.lookupError = null;
      this.addError = null;
      this.addSuccess = false;
    }
  }
};
</script>

<style scoped>
.product-lookup {
  max-width: 600px;
  margin: 0 auto;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 10px;
  background-color: #f8f9fa;
}

.lookup-section {
  margin-bottom: 20px;
}

.input-group {
  display: flex;
  gap: 10px;
  margin-top: 10px;
}

.upc-input {
  flex: 1;
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 5px;
  font-size: 16px;
}

.lookup-btn, .add-btn {
  padding: 10px 20px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 16px;
}

.lookup-btn {
  background-color: #17a2b8;
  color: white;
}

.lookup-btn:hover:not(:disabled) {
  background-color: #138496;
}

.lookup-btn:disabled {
  background-color: #6c757d;
  cursor: not-allowed;
}

.product-info {
  background-color: white;
  padding: 20px;
  border-radius: 5px;
  margin-top: 20px;
}

.product-details p {
  margin: 8px 0;
  font-size: 16px;
}

.expiration-section {
  margin: 20px 0;
}

.expiration-section label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
}

.date-input {
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 5px;
  font-size: 16px;
  width: 200px;
}

.add-btn {
  background-color: #28a745;
  color: white;
  margin-top: 15px;
}

.add-btn:hover:not(:disabled) {
  background-color: #218838;
}

.add-btn:disabled {
  background-color: #6c757d;
  cursor: not-allowed;
}

.error {
  color: #e74c3c;
  background-color: #fdf2f2;
  border: 1px solid #fecaca;
  border-radius: 5px;
  padding: 10px;
  margin: 10px 0;
}

.success {
  color: #155724;
  background-color: #d4edda;
  border: 1px solid #c3e6cb;
  border-radius: 5px;
  padding: 10px;
  margin: 10px 0;
}

h4 {
  color: #2c3e50;
  margin: 10px 0;
}
</style>