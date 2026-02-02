<template>
  <div class="post-detail">
    <div v-if="loading" class="loading">Loading post...</div>

    <div v-else-if="error" class="error">{{ error }}</div>

    <article v-else-if="currentPost">
      <img 
        v-if="currentPost.image" 
        :src="getImageUrl(currentPost.image)" 
        :alt="currentPost.title"
        class="featured-image"
      />

      <h1>{{ currentPost.title }}</h1>

      <div class="post-meta">
        <span>By {{ currentPost.author.username }}</span>
        <span>{{ formatDate(currentPost.created_at) }}</span>
        <span>   {{ currentPost.views }} views</span>
        <span>❤️ {{ currentPost.likes_count }} likes</span>
      </div>

      <div class="post-content" v-html="currentPost.content"></div>

      <button @click="goBack" class="back-btn">← Back to Home</button>
    </article>
  </div>
</template>

<script>
import { usePostStore } from '../stores/postStore'

export default {
  name: 'PostDetail',

  data() {
    return {
      postStore: null
    }
  },

  computed: {
    currentPost() {
      return this.postStore?.currentPost
    },
    loading() {
      return this.postStore?.loading || false
    },
    error() {
      return this.postStore?.error
    }
  },

  created() {
    this.postStore = usePostStore()
  },

  async mounted() {
    const postId = this.$route.params.id
    await this.postStore.fetchPost(postId)
  },

  methods: {
    getImageUrl(image) {
      if (!image) return ''
      // If already a full URL, return as-is
      if (image.startsWith('http')) {
        return image
      }
      // Otherwise, prepend backend URL
      return `http://localhost:8000${image}`
    },

    formatDate(date) {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    },

    goBack() {
      this.$router.push('/')
    }
  }
}
</script>

<style scoped>
.post-detail {
  max-width: 800px;
  margin: 0 auto;
}

.featured-image {
  width: 100%;
  height: 400px;
  object-fit: cover;
  border-radius: 10px;
  margin-bottom: 30px;
}

h1 {
  font-size: 36px;
  margin-bottom: 20px;
  color: #2c3e50;
}

.post-meta {
  display: flex;
  gap: 20px;
  margin-bottom: 30px;
  color: #666;
  font-size: 14px;
}

.post-content {
  line-height: 1.8;
  font-size: 18px;
  margin-bottom: 40px;
  white-space: pre-wrap;
}

.back-btn {
  background: #95a5a6;
  color: white;
  padding: 15px 30px;
  font-size: 18px;
}
</style>