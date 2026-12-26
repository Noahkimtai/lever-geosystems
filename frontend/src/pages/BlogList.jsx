import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { apiGet } from '../api/client'

function formatDate(iso) {
  return new Date(iso).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  })
}

function BlogList() {
  const [posts, setPosts] = useState(null)
  const [error, setError] = useState(false)

  useEffect(() => {
    apiGet('/posts/')
      .then(setPosts)
      .catch(() => setError(true))
  }, [])

  return (
    <section className="section blog-list">
      <span className="sheet-label mono">Blog</span>
      <h1>Field notes</h1>
      <p className="lede">
        Notes from the field, the design review, and the pipeline — written by the team doing
        the work.
      </p>

      {error && <p className="blog-state">Couldn&rsquo;t load posts right now. Try again shortly.</p>}
      {!error && posts === null && <p className="blog-state">Loading posts&hellip;</p>}
      {posts !== null && posts.length === 0 && <p className="blog-state">No posts yet — check back soon.</p>}

      <ul className="post-list">
        {posts?.map((post) => (
          <li key={post.slug}>
            <Link to={`/blog/${post.slug}`} className="post-card">
              <span className="post-date mono">{formatDate(post.published_at)}</span>
              <h2>{post.title}</h2>
              <p>{post.excerpt}</p>
              <span className="post-readmore mono">Read more &rarr;</span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  )
}

export default BlogList
