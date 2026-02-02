<template>
  <div class="create-post">
    <h1>Create New Post</h1>

    <form @submit.prevent="handleSubmit" class="post-form">
      <div class="form-group">
        <label for="title">Title *</label>
        <input 
          type="text" 
          id="title"
          v-model="form.title" 
          placeholder="Enter post title"
          required
        />
      </div>

      <div class="form-group">
        <label for="description">Description</label>
        <textarea 
          id="description"
          v-model="form.description" 
          placeholder="Short description (optional)"
          rows="3"
        ></textarea>
      </div>

      <div class="form-group">
        <label for="content">Content *</label>
        <textarea 
          id="content"
          v-model="form.content" 
          placeholder="Write your post content..."
          rows="10"
          required
        ></textarea>
      </div>

      <div class="form-group">
        <label for="image">Featured Image</label>
        <input 
          type="file" 
          id="image"
          @change="handleImageChange"
          accept="image/*"
        />
        <div v-if="imagePreview" class="image-preview">
          <img :src="imagePreview" alt="Preview" />
        </div>
      </div>

      <div class="form-actions">
        <button type="submit" :disabled="loading" class="submit-btn">
          {{ loading ? 'Creating...' : 'Create Post' }}
        </button>
        <button type="button" @click="goBack" class="cancel-btn">
          Cancel
        </button>
      </div>

      <div v-if="error" class="error-message">{{ error }}</div>
      <div v-if="success" class="success-message">Post created successfully!</div>
    </form>
  </div>
</template>

<script>
import { usePostStore } from '../stores/postStore'

export default {
  name: 'CreatePost',

  data() {
    return {
      postStore: null,
      form: {
        title: '',
        description: '',
        content: '',
        image: null
      },
      imagePreview: null,
      loading: false,
      error: null,
      success: false
    }
  },

  created() {
    this.postStore = usePostStore()
  },

  methods: {
    handleImageChange(event) {
      const file = event.target.files[0]
      if (file) {
        this.form.image = file
        const reader = new FileReader()
        reader.onload = (e) => {
          this.imagePreview = e.target.result
        }
        reader.readAsDataURL(file)
      }
    },

    async handleSubmit() {
      this.loading = true
      this.error = null
      this.success = false

      try {
        const formData = new FormData()
        formData.append('title', this.form.title)
        formData.append('content', this.form.content)
        formData.append('author_name', 'Anonymous')
        
        if (this.form.description) {
          formData.append('description', this.form.description)
        }
        
        if (this.form.image) {
          formData.append('image', this.form.image)
        }

        const response = await this.postStore.createPost(formData)
        this.success = true
        
        setTimeout(() => {
          this.$router.push(`/post/${response.id}`)
        }, 1000)

      } catch (err) {
        this.error = 'Failed to create post. Please try again.'
        console.error('Error creating post:', err)
      } finally {
        this.loading = false
      }
    },

    goBack() {
      this.$router.push('/')
    }
  }
}
</script>

<style scoped>
.create-post {
  max-width: 800px;
  margin: 0 auto;
}

h1 {
  text-align: center;
  margin-bottom: 30px;
  color: #2c3e50;
}

.post-form {
  background: white;
  padding: 30px;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.form-group {
  margin-bottom: 25px;
}

label {
  display: block;
  margin-bottom: 8px;
  font-weight: 600;
  color: #2c3e50;
}

input[type="text"],
textarea {
  width: 100%;
  padding: 12px;
  border: 2px solid #ddd;
  border-radius: 5px;
  font-size: 16px;
  font-family: inherit;
  outline: none;
}

input[type="text"]:focus,
textarea:focus {
  border-color: #3498db;
}

input[type="file"] {
  display: block;
  padding: 10px 0;
}

.image-preview {
  margin-top: 15px;
}

.image-preview img {
  max-width: 300px;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.form-actions {
  display: flex;
  gap: 15px;
  margin-top: 30px;
}

.submit-btn {
  flex: 1;
  background: #27ae60;
  color: white;
  padding: 15px;
  font-size: 16px;
  font-weight: 600;
}

.submit-btn:disabled {
  background: #95a5a6;
}

.cancel-btn {
  background: #95a5a6;
  color: white;
  padding: 15px 30px;
  font-size: 16px;
}

.error-message {
  margin-top: 20px;
  padding: 15px;
  background: #ffe5e5;
  color: #e74c3c;
  border-radius: 5px;
  text-align: center;
}

.success-message {
  margin-top: 20px;
  padding: 15px;
  background: #d4edda;
  color: #27ae60;
  border-radius: 5px;
  text-align: center;
}
</style>