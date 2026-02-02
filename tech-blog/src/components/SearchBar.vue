<template>
  <div class="search-bar">
    <input 
      type="text" 
      v-model="searchQuery"
      @input="onSearchDebounced"
      placeholder="Search posts..."
      class="search-input"
    />
    <button v-if="searchQuery" @click="clearSearch" class="clear-btn">✕</button>
    
    <!-- Show loading indicator while debouncing -->
    <span v-if="isTyping" class="typing-indicator">Searching...</span>
  </div>
</template>

<script>
export default {
  name: 'SearchBar',
  
  data() {
    return {
      searchQuery: '',
      debounceTimer: null,  // ← Store timer ID
      isTyping: false       // ← Show loading state
    }
  },

  mounted() {
    this.searchQuery = this.$route.query.search || ''
  },

  methods: {
    onSearchDebounced() {
      // Clear previous timer
      clearTimeout(this.debounceTimer)
      
      this.isTyping = true
      
      // Set new timer - wait 500ms
      this.debounceTimer = setTimeout(() => {
        this.isTyping = false
        this.$emit('search', this.searchQuery)
      }, 500)  // ← Wait 500ms after last keystroke
    },

    clearSearch() {
      this.searchQuery = ''
      clearTimeout(this.debounceTimer)
      this.isTyping = false
      this.$emit('search', '')
    }
  },

  beforeUnmount() {
    // Clean up timer when component is destroyed
    clearTimeout(this.debounceTimer)
  }
}
</script>

<style scoped>
.search-bar {
  position: relative;
  margin-bottom: 30px;
}

.search-input {
  width: 100%;
  padding: 15px;
  font-size: 16px;
  border: 2px solid #ddd;
  border-radius: 8px;
  outline: none;
}

.search-input:focus {
  border-color: #3498db;
}

.clear-btn {
  position: absolute;
  right: 10px;
  top: 50%;
  transform: translateY(-50%);
  background: #e74c3c;
  color: white;
  width: 30px;
  height: 30px;
  border-radius: 50%;
  padding: 0;
}

.typing-indicator {
  position: absolute;
  right: 50px;
  top: 50%;
  transform: translateY(-50%);
  color: #3498db;
  font-size: 12px;
  animation: pulse 1s infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}
</style>