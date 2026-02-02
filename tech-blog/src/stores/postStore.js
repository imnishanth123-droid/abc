import { defineStore } from 'pinia'
import axios from 'axios'

const API_URL = 'http://localhost:8000/api'

export const usePostStore = defineStore('posts', {
  state: () => ({
    posts: [],
    currentPost: null,
    total: 0,
    page: 1,
    pages: 1,
    limit: 10,
    loading: false,
    error: null
  }),

  actions: {
    async fetchPosts(page = 1, search = '') {
      this.loading = true
      this.error = null
      
      try {
        const params = { page, limit: this.limit }
        if (search) params.search = search

        const { data } = await axios.get(`${API_URL}/posts`, { params })
        
        // ✅ FIX: Add "liked" property to each post
        this.posts = data.posts.map(post => ({
          ...post,
          liked: false  // Default: not liked
        }))
        
        this.total = data.total
        this.page = data.page
        this.pages = data.pages
      } catch (err) {
        this.error = err.message
        console.error('Error fetching posts:', err)
      } finally {
        this.loading = false
      }
    },

    async fetchPost(id) {
      this.loading = true
      this.error = null
      
      try {
        const { data } = await axios.get(`${API_URL}/posts/${id}`)
        
        // ✅ FIX: Add "liked" property
        this.currentPost = {
          ...data,
          liked: false
        }
      } catch (err) {
        this.error = err.message
        console.error('Error fetching post:', err)
      } finally {
        this.loading = false
      }
    },

    async createPost(formData) {
      try {
        const { data } = await axios.post(`${API_URL}/posts`, formData, {
          headers: { 'Content-Type': 'multipart/form-data' }
        })
        return data
      } catch (err) {
        throw err
      }
    },

    async deletePost(postId) {
      try {
        await axios.delete(`${API_URL}/posts/${postId}`)
        this.posts = this.posts.filter(p => p.id !== postId)
      } catch (err) {
        throw err
      }
    },

    // ✅ COMPLETE FIX for toggleLike
    async toggleLike(postId) {
      try {
        // 1. Call backend API (FIX: use API_URL and get response)
        const { data } = await axios.post(`${API_URL}/posts/${postId}/like`)
        
        // 2. Find the post in local state
        const post = this.posts.find(p => p.id === postId)
        
        if (post) {
          // 3. Toggle UI state
          post.liked = !post.liked
          
          // 4. Update count from backend response
          post.likes_count = data.likes_count
        }

        // 5. Update currentPost if viewing post detail
        if (this.currentPost && this.currentPost.id === postId) {
          this.currentPost.liked = !this.currentPost.liked
          this.currentPost.likes_count = data.likes_count
        }

        return data
      } catch (err) {
        console.error('Error toggling like:', err)
        throw err
      }
    }
  }
})