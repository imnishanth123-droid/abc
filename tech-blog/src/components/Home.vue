<template>
  <div class="home">
    <h1>Latest Tech Posts</h1>

    <SearchBar @search="handleSearch" />

    <div v-if="loading" class="loading">Loading posts...</div>

    <div v-else-if="error" class="error">{{ error }}</div>

    <div v-else>
      <div class="blog-grid">
        <BlogCard
          v-for="post in posts"
          :key="post.id"
          :post="post"
          @click="goToPost(post.id)" @Like="handleLiking"
        />
      </div>

      <Pagination 
        :page="page" 
        :pages="pages" 
        @change="handlePageChange" 
      />
    </div>
  </div>
</template>

<script>
import { usePostStore } from '../stores/postStore'
import BlogCard from '../components/BlogCard.vue'
import SearchBar from '../components/SearchBar.vue'
import Pagination from '../components/Pagination.vue'

export default {
  name: 'Home',

  components: {
    BlogCard,
    SearchBar,
    Pagination
  },

  data() {
    return {
      postStore: null
    }
  },

  computed: {
    posts() {
      return this.postStore?.posts || []
    },
    loading() {
      return this.postStore?.loading || false
    },
    error() {
      return this.postStore?.error
    },
    page() {
      return this.postStore?.page || 1
    },
    pages() {
      return this.postStore?.pages || 1
    }
  },

  created() {
    this.postStore = usePostStore()
  },

  async mounted() {
    const page = parseInt(this.$route.query.page) || 1
    const search = this.$route.query.search || ''
    await this.postStore.fetchPosts(page, search)
  },

  methods: {
    async handlePageChange(newPage) {
      const search = this.$route.query.search || ''
      await this.$router.push({ path: '/', query: { page: newPage, search } })
      await this.postStore.fetchPosts(newPage, search)
      window.scrollTo(0, 0)
    },

    async handleSearch(query) {
      await this.$router.push({ path: '/', query: { page: 1, search: query } })
      await this.postStore.fetchPosts(1, query)
    },

    goToPost(id) {
      this.$router.push(`/post/${id}`)
    },
    handleLiking(postId){
      this.postStore.toggleLike(postId);
    }
  }
}
</script>

<style scoped>
.home h1 {
  text-align: center;
  margin-bottom: 30px;
  color: #2c3e50;
}

.blog-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 30px;
  margin-bottom: 40px;
}

.loading, .error {
  text-align: center;
  padding: 40px;
  font-size: 18px;
}

.error {
  color: #e74c3c;
}
</style>