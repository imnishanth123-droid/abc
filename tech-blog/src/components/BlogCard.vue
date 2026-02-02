<template>
  <div class="blog-card" @click="$emit('click')">
    <LazyImage v-if="post.image" :src="fullImageUrl" :alt="post.title" />
    
    <div class="card-content">
      <h3>{{ post.title }}</h3>
      <p class="description">{{ post.description || excerpt }}</p>
      
      <div class="card-meta">
        <span class="author">By {{ post.author.username }}</span>
        <span class="date">{{ formatDate(post.created_at) }}</span>
      </div>

        <button 
        @click.stop="handleLike" 
        :class="{ liked: isLiked }"
        class="like-btn"
      >
        {{ post.liked ? '❤️' : '🤍' }} 
      </button>


      <slot name="actions"></slot>
    </div>
  </div>
</template>

<script>
import LazyImage from './LazyImage.vue'

export default {
  name: 'BlogCard',
  
  components: {
    LazyImage
  },

  props: {
    post: {
      type: Object,
      required: true
    }
    
  },

  computed: {
    fullImageUrl() {
      if (!this.post.image) return ''
      
      // If image starts with http/https, it's already a full URL
      if (this.post.image.startsWith('http')) {
        return this.post.image
      }
      
      // Otherwise, it's a local upload
      return `http://localhost:8000${this.post.image}`
    },

    excerpt() {
      return this.post.content.substring(0, 150) + '...'
    }
  },

  methods: {
    formatDate(date) {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    },
    handleLike(){
        this.$emit('Like', this.post.id);
    }
  }
}
</script>

<style scoped>
.blog-card {
  background: white;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  transition: transform 0.3s, box-shadow 0.3s;
  cursor: pointer;
}
button.liked {
  color: red;
}
.blog-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 5px 20px rgba(0,0,0,0.15);
}

.card-content {
  padding: 20px;
}

h3 {
  margin: 0 0 10px;
  color: #2c3e50;
}

.description {
  color: #666;
  margin: 10px 0;
  line-height: 1.6;
}

.card-meta {
  display: flex;
  gap: 15px;
  margin: 15px 0;
  font-size: 14px;
  color: #888;
}

.card-stats {
  display: flex;
  gap: 15px;
  font-size: 14px;
  color: #666;
}
</style>