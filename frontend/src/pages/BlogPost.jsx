import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { apiGet } from '../api/client'

function formatDate(iso) {
  return new Date(iso).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  })
}

function BlogPost() {
  const { slug } = useParams()
  const [post, setPost] = useState(null)
  const [notFound, setNotFound] = useState(false)

  useEffect(() => {
    setPost(null)
    setNotFound(false)
    apiGet(`/posts/${slug}/`)
      .then(setPost)
      .catch(() => setNotFound(true))
  }, [slug])

  return (
    <article className="section post">
      <Link to="/blog" className="post-back mono">
        &larr; All posts
      </Link>

      {notFound && <p className="blog-state">That post doesn&rsquo;t exist, or isn&rsquo;t published.</p>}
      {!notFound && post === null && <p className="blog-state">Loading&hellip;</p>}

      {post && (
        <>
          <span className="post-date mono">{formatDate(post.published_at)}</span>
          <h1>{post.title}</h1>
          <div className="post-body">
            {post.body.split('\n\n').map((paragraph, i) => (
              <p key={i}>{paragraph}</p>
            ))}
          </div>
        </>
      )}
    </article>
  )
}

export default BlogPost
