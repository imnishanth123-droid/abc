<template>
  <div class="pagination" v-if="pages > 1">
    <button 
      @click="goToPage(page - 1)" 
      :disabled="page === 1"
      class="btn-prev"
    >
      ← Previous
    </button>

    <div class="page-numbers">
      <button
        v-for="pageNum in visiblePages"
        :key="pageNum"
        @click="goToPage(pageNum)"
        :class="{ active: pageNum === page }"
        class="page-btn"
      >
        {{ pageNum }}
      </button>
    </div>

    <button 
      @click="goToPage(page + 1)" 
      :disabled="page === pages"
      class="btn-next"
    >
      Next →
    </button>
  </div>
</template>

<script>
export default {
  name: 'Pagination',
  
  props: {
    page: {
      type: Number,
      required: true
    },
    pages: {
      type: Number,
      required: true
    }
  },

  computed: {
    visiblePages() {
      const pages = []
      const start = Math.max(1, this.page - 2)
      const end = Math.min(this.pages, this.page + 2)

      for (let i = start; i <= end; i++) {
        pages.push(i)
      }

      return pages
    }
  },

  methods: {
    goToPage(pageNum) {
      if (pageNum >= 1 && pageNum <= this.pages) {
        this.$emit('change', pageNum)
      }
    }
  }
}
</script>

<style scoped>
.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 10px;
  margin: 40px 0;
}

.page-numbers {
  display: flex;
  gap: 5px;
}

.page-btn {
  width: 40px;
  height: 40px;
  background: white;
  border: 1px solid #ddd;
}

.page-btn.active {
  background: #3498db;
  color: white;
  border-color: #3498db;
}

.btn-prev, .btn-next {
  background: #2c3e50;
  color: white;
}

button:disabled {
  background: #ccc;
  cursor: not-allowed;
}
</style>