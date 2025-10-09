<template>
  <div class="manual-entry">
    <h3>Manual Entry</h3>
    <p class="subtitle">Can't find your product? Add it manually:</p>
    
    <form @submit.prevent="submitManualEntry" class="entry-form">
      <div class="form-group">
        <label for="manual-upc">UPC/Barcode *</label>
        <input 
          id="manual-upc"
          v-model="manualProduct.gtin" 
          type="text" 
          placeholder="Enter UPC/Barcode"
          required
          class="form-input"
        >
      </div>
      
      <div class="form-group">
        <label for="manual-name">Product Name *</label>
        <input 
          id="manual-name"
          v-model="manualProduct.name" 
          type="text" 
          placeholder="Enter product name"
          required
          class="form-input"
        >
      </div>
      
      <div class="form-group">
        <label for="manual-brand">Brand *</label>
        <input 
          id="manual-brand"
          v-model="manualProduct.brand" 
          type="text" 
          placeholder="Enter brand name"
          required
          class="form-input"
        >
      </div>
      
      <div class="form-group">
        <label for="manual-expiration">Expiration Date</label>
        <input 
          id="manual-expiration"
          v-model="manualProduct.expiration_date" 
          type="date" 
          class="form-input"
        >
      </div>
      
      <button type="submit" :disabled="!isFormValid || submitLoading" class="submit-btn">
        {{ submitLoading ? 'Adding...' : 'Add to Pantry' }}
      </button>
    </form>
    
    <div v-if="submitError" class="error">{{ submitError }}</div>
    <div v-if="submitSuccess" class="success">Item successfully added to pantry!</div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: "ManualEntry",
  data() {
    return {
      manualProduct: {
        gtin: '',
        name: '',
        brand: '',
        expiration_date: ''
      },
      submitLoading: false,
      submitError: null,
      submitSuccess: false
    };
  },
  computed: {
    isFormValid() {
      return this.manualProduct.gtin.trim() && 
             this.manualProduct.name.trim() && 
             this.manualProduct.brand.trim();
    }
  },
  methods: {
    async submitManualEntry() {
      if (!this.isFormValid) return;
      
      this.submitLoading = true;
      this.submitError = null;
      this.submitSuccess = false;
      
      try {
        // Use the manual insert endpoint to add the product
        const params = new URLSearchParams({
          gtin: this.manualProduct.gtin,
          name: this.manualProduct.name,
          brand: this.manualProduct.brand
        });

        if (this.manualProduct.expiration_date) {
          params.append('expiration_date', this.manualProduct.expiration_date);
        }

        await axios.post(`http://localhost:8000/insert-manual?${params.toString()}`);

        this.submitSuccess = true;
        this.$emit('itemAdded'); // Notify parent component to refresh inventory
        
        // Reset form after success
        setTimeout(() => {
          this.resetForm();
        }, 2000);
        
      } catch (error) {
        console.error('Error adding manual entry:', error);
        if (error.response && error.response.status === 409) {
          this.submitError = error.response.data.detail || 'This item already exists in your pantry.';
        } else {
          this.submitError = 'Failed to add item to pantry. Please check your input.';
        }
      } finally {
        this.submitLoading = false;
      }
    },
    
    resetForm() {
      this.manualProduct = {
        gtin: '',
        name: '',
        brand: '',
        expiration_date: ''
      };
      this.submitError = null;
      this.submitSuccess = false;
    }
  }
};
</script>

<style scoped>
.manual-entry {
  max-width: 600px;
  margin: 20px auto;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 10px;
  background-color: #f8f9fa;
}

.subtitle {
  color: #666;
  margin-bottom: 20px;
  font-style: italic;
}

.entry-form {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.form-group label {
  font-weight: bold;
  margin-bottom: 5px;
  color: #2c3e50;
}

.form-input {
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 5px;
  font-size: 16px;
}

.form-input:focus {
  outline: none;
  border-color: #3498db;
  box-shadow: 0 0 5px rgba(52, 152, 219, 0.3);
}

.submit-btn {
  padding: 12px 20px;
  background-color: #e67e22;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 16px;
  margin-top: 10px;
}

.submit-btn:hover:not(:disabled) {
  background-color: #d35400;
}

.submit-btn:disabled {
  background-color: #6c757d;
  cursor: not-allowed;
}

.error {
  color: #e74c3c;
  background-color: #fdf2f2;
  border: 1px solid #fecaca;
  border-radius: 5px;
  padding: 10px;
  margin-top: 15px;
}

.success {
  color: #155724;
  background-color: #d4edda;
  border: 1px solid #c3e6cb;
  border-radius: 5px;
  padding: 10px;
  margin-top: 15px;
}

h3 {
  color: #2c3e50;
  margin-bottom: 10px;
}
</style>