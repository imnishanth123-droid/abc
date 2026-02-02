<template>
  <div class="lazy-image" ref="imageContainer">
    <img 
      v-if="isVisible || isSSR" 
      :src="src" 
      :alt="alt"
      @load="onLoad"
      @error="onError"
      :class="{ loaded: imageLoaded }"
    />
    <div v-else class="placeholder">
      <span>📷</span>
    </div>
  </div>
</template>

<script>
export default {
  name: 'LazyImage',
  
  props: {
    src: {
      type: String,
      required: true
    },
    alt: {
      type: String,
      default: 'Image'
    }
  },

  data() {
    return {
      isVisible: false,
      imageLoaded: false,
      observer: null,
      isSSR: false
    }
  },

  mounted() {
    // Check if we're in browser
    if (typeof window === 'undefined') {
      this.isSSR = true
      return
    }

    // Check if IntersectionObserver is supported
    if (!('IntersectionObserver' in window)) {
      this.isVisible = true
      return
    }

    // Set up intersection observer
    this.observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            this.isVisible = true
            if (this.observer) {
              this.observer.disconnect()
            }
          }
        })
      },
      {
        rootMargin: '50px' // Load images 50px before they enter viewport
      }
    )

    if (this.$refs.imageContainer) {
      this.observer.observe(this.$refs.imageContainer)
    }
  },

  beforeUnmount() {
    if (this.observer) {
      this.observer.disconnect()
    }
  },

  methods: {
    onLoad() {
      this.imageLoaded = true
    },

    onError() {
      console.error('Failed to load image:', this.src)
      this.imageLoaded = true // Show broken image
    }
  }
}
</script>

<style scoped>
.lazy-image {
  width: 100%;
  height: 200px;
  overflow: hidden;
  border-radius: 8px;
  background: #f0f0f0;
  position: relative;
}

.lazy-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  opacity: 0;
  transition: opacity 0.3s ease-in-out;
}

.lazy-image img.loaded {
  opacity: 1;
}

.placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
  font-size: 48px;
}

@keyframes loading {
  0% {
    background-position: 200% 0;
  }
  100% {
    background-position: -200% 0;
  }
}
</style>