from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
from datetime import datetime, timedelta
import random

# Sample tech images (using placeholder service)
TECH_IMAGES = [
    "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=800&h=600&fit=crop",  # Code on screen
    "https://images.unsplash.com/photo-1515879218367-8466d910aaa4?w=800&h=600&fit=crop",  # Developer coding
    "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=800&h=600&fit=crop",  # Computer desk
    "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=800&h=600&fit=crop",  # Code closeup
    "https://images.unsplash.com/photo-1504639725590-34d0984388bd?w=800&h=600&fit=crop",  # Developer workspace
    "https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=800&h=600&fit=crop",  # Code laptop
    "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800&h=600&fit=crop",  # Tech background
    "https://images.unsplash.com/photo-1518770660439-4636190af475?w=800&h=600&fit=crop",  # Technology
    "https://images.unsplash.com/photo-1537432376769-00f5c2f4c8d2?w=800&h=600&fit=crop",  # Laptop code
    "https://images.unsplash.com/photo-1510915361894-db8b60106cb1?w=800&h=600&fit=crop",  # Computer code
]

# Sample blog posts
POSTS = [
    {
        "title": "Getting Started with Vue 3 and the Composition API",
        "description": "Learn how to build modern web applications using Vue 3's powerful Composition API",
        "content": """Vue 3 introduces the Composition API, a new way to organize component logic that makes it easier to reuse code and reason about complex components.

The Composition API provides better TypeScript support and allows you to group related code together, rather than splitting it across different options like data, methods, and computed.

Key benefits:
- Better code organization
- Improved TypeScript support
- Easier logic reuse
- Better performance

To get started, you'll use the setup() function as the entry point for your component logic. Inside setup(), you can use reactive refs, computed properties, and lifecycle hooks.""",
        "author_name": "Sarah Chen"
    },
    {
        "title": "Understanding Server-Side Rendering in Modern Web Apps",
        "description": "Deep dive into SSR benefits, implementation strategies, and best practices",
        "content": """Server-Side Rendering (SSR) has become crucial for modern web applications. It improves SEO, provides faster initial page loads, and enhances the user experience.

Why SSR matters:
1. SEO Optimization - Search engines can easily crawl your content
2. Performance - Faster First Contentful Paint (FCP)
3. Social Media Sharing - Proper meta tags for link previews
4. Accessibility - Content available without JavaScript

Implementation approaches vary by framework. Vue offers vue-server-renderer, React has Next.js, and there are many other solutions available.""",
        "author_name": "Mike Johnson"
    },
    {
        "title": "FastAPI: The Modern Python Web Framework",
        "description": "Why FastAPI is becoming the go-to choice for Python APIs",
        "content": """FastAPI is a modern, fast web framework for building APIs with Python 3.7+ based on standard Python type hints.

Key features:
- Extremely fast performance (on par with NodeJS and Go)
- Automatic API documentation with Swagger UI
- Built-in data validation using Pydantic
- Async/await support for better concurrency
- Easy to learn and use

FastAPI leverages Python type hints to provide automatic request validation, serialization, and documentation. This reduces boilerplate code and catches errors early.""",
        "author_name": "Alex Rodriguez"
    },
    {
        "title": "Mastering CSS Grid Layout in 2024",
        "description": "Complete guide to building responsive layouts with CSS Grid",
        "content": """CSS Grid has revolutionized web layout design. Unlike Flexbox which is one-dimensional, Grid is a two-dimensional system that can handle both rows and columns.

Grid basics:
- Define grid containers with display: grid
- Create columns with grid-template-columns
- Create rows with grid-template-rows
- Place items with grid-column and grid-row
- Use grid-gap for spacing

Modern browsers have excellent Grid support, making it the perfect choice for responsive layouts without media query complexity.""",
        "author_name": "Emily Watson"
    },
    {
        "title": "PostgreSQL Performance Tuning Tips",
        "description": "Optimize your database queries and improve application speed",
        "content": """PostgreSQL is powerful, but poor performance can hurt your application. Here are essential tuning tips:

1. Indexing Strategy
- Add indexes on frequently queried columns
- Use EXPLAIN ANALYZE to understand query plans
- Avoid over-indexing (slows writes)

2. Query Optimization
- Use WHERE clauses effectively
- Avoid SELECT * in production
- Use JOINs instead of subqueries when possible

3. Connection Pooling
- Use pgBouncer or similar tools
- Limit max connections appropriately

4. Regular Maintenance
- Run VACUUM and ANALYZE regularly
- Monitor slow query logs""",
        "author_name": "David Kumar"
    },
    {
        "title": "Introduction to TypeScript for JavaScript Developers",
        "description": "Making the transition from JavaScript to TypeScript",
        "content": """TypeScript adds static typing to JavaScript, catching errors at compile time rather than runtime.

Benefits for JavaScript developers:
- Better IDE support with autocomplete
- Catch bugs before deployment
- Improved code documentation
- Easier refactoring

Getting started is simple - just rename .js files to .ts and gradually add type annotations. Start with simple types like string, number, and boolean, then move to interfaces and generics.

The TypeScript compiler is highly configurable, allowing you to adopt TypeScript at your own pace.""",
        "author_name": "Rachel Green"
    },
    {
        "title": "Building RESTful APIs: Best Practices",
        "description": "Design principles for scalable and maintainable REST APIs",
        "content": """Well-designed REST APIs are crucial for modern applications. Follow these best practices:

1. Use HTTP Methods Correctly
- GET for retrieval
- POST for creation
- PUT/PATCH for updates
- DELETE for removal

2. Proper Status Codes
- 200 OK for success
- 201 Created for new resources
- 400 Bad Request for client errors
- 500 Internal Server Error for server issues

3. Versioning
- Use URL versioning: /api/v1/users
- Or header-based versioning

4. Pagination
- Implement limit and offset
- Return total count in responses

5. Error Handling
- Consistent error response format
- Meaningful error messages""",
        "author_name": "Tom Anderson"
    },
    {
        "title": "React Hooks: A Complete Guide",
        "description": "Understanding useState, useEffect, and custom hooks",
        "content": """React Hooks transformed how we write React components. Instead of class components, we now use functional components with hooks.

Essential Hooks:

useState - Manage component state
const [count, setCount] = useState(0)

useEffect - Side effects and lifecycle
useEffect(() => {
  // Component did mount/update
  return () => {
    // Cleanup
  }
}, [dependencies])

useContext - Access context
const theme = useContext(ThemeContext)

Custom hooks let you extract and reuse stateful logic across components. They're just functions that use other hooks!""",
        "author_name": "Lisa Park"
    },
    {
        "title": "Docker Containers for Development",
        "description": "Containerize your development environment for consistency",
        "content": """Docker containers ensure your application runs the same everywhere - from development to production.

Why use Docker:
- Consistent environments across team
- Isolate dependencies
- Easy onboarding for new developers
- Simple deployment process

Basic Dockerfile example:
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]

Use docker-compose for multi-container applications with databases, Redis, etc.""",
        "author_name": "James Wilson"
    },
    {
        "title": "Git Workflow Best Practices",
        "description": "Effective branching strategies and collaboration patterns",
        "content": """A solid Git workflow prevents conflicts and keeps your codebase clean.

Popular strategies:

1. Feature Branching
- Create branch for each feature
- Merge via pull requests
- Delete after merging

2. Gitflow
- main: production code
- develop: integration branch
- feature/*: new features
- release/*: release preparation
- hotfix/*: urgent fixes

3. Commit Messages
- Use present tense
- Be descriptive
- Reference issue numbers

4. Pull Requests
- Keep them small and focused
- Request reviews from teammates
- Use PR templates""",
        "author_name": "Nina Patel"
    },
    {
        "title": "JavaScript ES6+ Features You Should Know",
        "description": "Modern JavaScript features that improve your code",
        "content": """ES6 and beyond introduced powerful features to JavaScript.

Essential features:

1. Arrow Functions
const add = (a, b) => a + b

2. Destructuring
const { name, age } = person
const [first, second] = array

3. Spread Operator
const newArray = [...oldArray, newItem]

4. Template Literals
const message = `Hello, ${name}!`

5. Promises & Async/Await
async function fetchData() {
  const response = await fetch(url)
  return response.json()
}

6. Modules
import { something } from './module'
export default MyComponent

These features make JavaScript more expressive and easier to read.""",
        "author_name": "Carlos Martinez"
    },
    {
        "title": "Web Security Fundamentals",
        "description": "Protect your web applications from common vulnerabilities",
        "content": """Web security is critical. Here are the most common vulnerabilities:

1. XSS (Cross-Site Scripting)
- Never trust user input
- Sanitize all data
- Use Content Security Policy

2. SQL Injection
- Use parameterized queries
- Never concatenate SQL strings
- Use ORMs when possible

3. CSRF (Cross-Site Request Forgery)
- Use CSRF tokens
- SameSite cookie attribute
- Verify origin headers

4. Authentication
- Hash passwords (bcrypt, Argon2)
- Use HTTPS only
- Implement rate limiting

5. Authorization
- Validate permissions server-side
- Never trust client-side checks
- Use role-based access control""",
        "author_name": "Jennifer Lee"
    },
    {
        "title": "Responsive Web Design Principles",
        "description": "Building websites that work on all devices",
        "content": """Responsive design ensures your website works on phones, tablets, and desktops.

Key principles:

1. Mobile-First Approach
- Start with mobile layout
- Progressively enhance for larger screens

2. Flexible Grids
- Use percentages instead of pixels
- CSS Grid and Flexbox

3. Media Queries
@media (min-width: 768px) {
  /* Tablet styles */
}

4. Flexible Images
img {
  max-width: 100%;
  height: auto;
}

5. Viewport Meta Tag
<meta name="viewport" content="width=device-width, initial-scale=1">

6. Touch-Friendly
- Minimum tap target: 44x44px
- Adequate spacing between elements""",
        "author_name": "Kevin Brown"
    },
    {
        "title": "Node.js Event Loop Explained",
        "description": "Understanding asynchronous JavaScript and the event loop",
        "content": """The event loop is what makes Node.js non-blocking and efficient.

How it works:

1. Call Stack
- Executes synchronous code
- LIFO (Last In, First Out)

2. Callback Queue
- Holds callbacks from async operations
- FIFO (First In, First Out)

3. Event Loop
- Monitors call stack and callback queue
- Pushes callbacks to stack when empty

4. Phases
- Timers: setTimeout, setInterval
- I/O callbacks: Most callbacks
- Idle, prepare: Internal use
- Poll: Retrieve new I/O events
- Check: setImmediate callbacks
- Close callbacks: socket.on('close')

Understanding this helps write efficient async code.""",
        "author_name": "Amanda Foster"
    },
    {
        "title": "Testing JavaScript Applications",
        "description": "Unit testing, integration testing, and E2E testing strategies",
        "content": """Comprehensive testing ensures code quality and prevents regressions.

Testing pyramid:

1. Unit Tests (Most)
- Test individual functions
- Fast and isolated
- Use Jest, Vitest

2. Integration Tests
- Test component interactions
- Test API endpoints
- Use Testing Library

3. E2E Tests (Least)
- Test entire user flows
- Slow but comprehensive
- Use Playwright, Cypress

Best practices:
- Write tests before fixing bugs
- Aim for 80%+ coverage
- Test behavior, not implementation
- Keep tests simple and readable
- Use descriptive test names""",
        "author_name": "Robert Taylor"
    },
    {
        "title": "Microservices Architecture Patterns",
        "description": "Designing scalable distributed systems",
        "content": """Microservices break monolithic apps into smaller, independent services.

Key patterns:

1. API Gateway
- Single entry point
- Request routing
- Authentication

2. Service Discovery
- Services find each other dynamically
- Consul, Eureka

3. Circuit Breaker
- Prevent cascading failures
- Graceful degradation

4. Event Sourcing
- Store state changes as events
- Replay for reconstruction

5. CQRS
- Separate read and write models
- Optimize each independently

Challenges:
- Distributed data management
- Network latency
- Deployment complexity
- Debugging difficulties""",
        "author_name": "Sophia Williams"
    },
    {
        "title": "GraphQL vs REST: Choosing the Right API",
        "description": "Comparing modern API design approaches",
        "content": """GraphQL and REST both have their place in modern development.

GraphQL advantages:
- Request exactly what you need
- Single endpoint
- Strong typing
- No over/under-fetching
- Real-time with subscriptions

REST advantages:
- Simple and familiar
- Better caching
- Easier debugging
- No special client needed
- Established best practices

When to use GraphQL:
- Complex data requirements
- Mobile apps (save bandwidth)
- Rapid frontend iteration

When to use REST:
- Simple CRUD operations
- Public APIs
- Heavy caching needs
- File uploads/downloads

Both can coexist in the same application.""",
        "author_name": "Daniel Kim"
    },
    {
        "title": "Progressive Web Apps (PWA) in 2024",
        "description": "Building app-like experiences for the web",
        "content": """PWAs combine the best of web and mobile apps.

Core features:

1. Service Workers
- Offline functionality
- Background sync
- Push notifications

2. Web App Manifest
{
  "name": "My PWA",
  "short_name": "PWA",
  "start_url": "/",
  "display": "standalone",
  "icons": [...]
}

3. HTTPS Required
- Mandatory for service workers
- Security and trust

4. Responsive Design
- Works on all devices
- Touch and mouse support

Benefits:
- Installable on home screen
- Works offline
- Fast loading
- No app store needed
- Automatic updates""",
        "author_name": "Olivia Martinez"
    },
    {
        "title": "Redis Caching Strategies",
        "description": "Speed up your application with intelligent caching",
        "content": """Redis is an in-memory data store perfect for caching.

Common patterns:

1. Cache-Aside
- App checks cache first
- On miss, fetch from DB and cache
- Lazy loading

2. Write-Through
- Write to cache and DB simultaneously
- Always in sync
- Higher write latency

3. Write-Behind
- Write to cache immediately
- Async write to DB
- Risk of data loss

Cache eviction policies:
- LRU (Least Recently Used)
- LFU (Least Frequently Used)
- TTL (Time To Live)

Best practices:
- Set appropriate TTLs
- Use cache tags for invalidation
- Monitor hit/miss ratios
- Handle cache failures gracefully""",
        "author_name": "Chris Thompson"
    },
    {
        "title": "CI/CD Pipeline Best Practices",
        "description": "Automating your development workflow",
        "content": """Continuous Integration and Deployment streamline development.

Pipeline stages:

1. Source Control
- Push code to Git
- Trigger pipeline

2. Build
- Install dependencies
- Compile code
- Run linters

3. Test
- Unit tests
- Integration tests
- Security scans

4. Deploy
- Staging environment
- Production (after approval)

Tools:
- GitHub Actions
- GitLab CI
- Jenkins
- CircleCI

Best practices:
- Keep builds fast
- Fail fast
- Test in production-like environments
- Automate everything
- Monitor deployments""",
        "author_name": "Michelle Davis"
    }
]

def seed_database():
    db = SessionLocal()
    
    try:
        # Check if already seeded
        existing_count = db.query(models.Post).count()
        if existing_count > 0:
            print(f"⚠️  Database already has {existing_count} posts.")
            response = input("Do you want to clear and reseed? (yes/no): ")
            if response.lower() != 'yes':
                print("❌ Seeding cancelled.")
                return
            
            # Clear existing posts
            db.query(models.Post).delete()
            db.commit()
            print("🗑️  Cleared existing posts.")
        
        print("🌱 Seeding database...")
        
        # Create posts
        for i, post_data in enumerate(POSTS):
            # Random date in last 60 days
            days_ago = random.randint(0, 60)
            created_date = datetime.utcnow() - timedelta(days=days_ago)
            
            post = models.Post(
                title=post_data["title"],
                description=post_data["description"],
                content=post_data["content"],
                author_name=post_data["author_name"],
                image=TECH_IMAGES[i % len(TECH_IMAGES)],
                views=random.randint(50, 5000),
                likes=random.randint(5, 500),
                created_at=created_date,
                updated_at=created_date
            )
            
            db.add(post)
            print(f"  ✅ Created: {post_data['title'][:50]}...")
        
        db.commit()
        
        total = db.query(models.Post).count()
        print(f"\n🎉 Successfully seeded {total} posts!")
        print(f"📷 All posts have images for lazy loading testing")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()