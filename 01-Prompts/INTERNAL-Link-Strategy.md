# 🔗 Internal Link Strategy & Schema Markup Prompt

Use this prompt to develop a strategic internal linking plan that maximizes SEO authority and improves user navigation.

---

## 🎯 Internal Link Strategy Prompt

```
You are an expert SEO strategist. Create a comprehensive internal linking strategy for the 
following content collection.

---

WEBSITE/BLOG INFO:
- Business type: [E.g., "SaaS", "Local service business"]
- Main topic area: [E.g., "Digital marketing"]
- Target audience: [E.g., "Small business owners"]
- Website size: [E.g., "50 existing blog posts", "Starting fresh"]

EXISTING CONTENT:
[List your existing major pages/blog posts, or describe your content plan]

GOAL:
- Improve rankings for: [Main target keywords]
- Increase page authority distributed to: [Priority pages]
- Improve user journey: [User path you want to optimize]

---

ANALYSIS & RECOMMENDATIONS:

1. CONTENT MAPPING:
   - Identify all content pieces
   - Categorize by: (Pillar / Cluster / Supporting)
   - Identify "hub" pages (pages that should receive most links)
   - Identify "spoke" pages (pages that should link OUT)

2. LINK JUICE FLOW ANALYSIS:
   - How authority currently flows through internal links
   - Which pages are isolated (not linked well)?
   - Which pages should receive more authority?
   - Link distribution recommendations

3. ANCHOR TEXT STRATEGY:
   - Recommended anchor text for each major link
   - Keyword anchor vs. branded vs. natural
   - Anchor text distribution (% exact match vs. other types)

4. LINKING OPPORTUNITIES:
   - Current outgoing internal links: [Count]
   - Recommended additional links: [Specific opportunities]
   - Cross-cluster linking suggestions
   - Contextual link placement (where in content to add links)

5. SITEMAP REVIEW:
   - Recommended main navigation structure
   - Breadcrumb recommendations
   - XML sitemap organization

6. IMPLEMENTATION PLAN:
   - Phase 1 (high priority): [Specific links to add immediately]
   - Phase 2 (medium priority): [Links to add within 1-2 weeks]
   - Phase 3 (ongoing): [Continuous linking opportunities]

---

OUTPUT FORMAT:

## Site Internal Linking Audit

### Current State
- Total pages: [X]
- Total internal links: [X]
- Average links per page: [X]
- Opportunity assessment: [Analysis]

### Link Hub Pages (Should Receive Most Links)
1. [Page 1] - Why it's important
2. [Page 2] - Why it's important
3. [Page 3] - Why it's important

### Link Distribution Map

| Source Page | Target Page | Anchor Text | Current | Recommended |
|------------|------------|-------------|---------|-------------|
| Pillar: "[Title]" | Cluster: "[Title]" | "Read full guide to..." | ✓ | ✓ |
| Blog 1 | Blog 2 | "[Keyword phrase]" | ✗ | ✓ |
| Homepage | Service page | "[Service name]" | ✓ | ✓ |

### Specific Linking Recommendations

**Add These Internal Links:**

1. Link FROM: [Source page H2]
   - TO: [Target page title]
   - PLACEMENT: [After paragraph X]
   - ANCHOR TEXT: "[Suggested anchor text]"
   - WHY: [SEO benefit]

[Repeat for 10-15 specific recommendations]

### Anchor Text Strategy

Recommended distribution for [MAIN_TOPIC]:
- Exact match keywords: 30%
- Branded anchors: 20%
- Natural language anchors: 40%
- Generic anchors ("learn more", etc.): 10%

### Schema Markup Recommendations

[See section below for schema details]

---

IMPLEMENTATION CHECKLIST:
- [ ] Homepage clearly links to main content hubs
- [ ] Pillar pages link to all major clusters
- [ ] Cluster pages link back to pillar
- [ ] Related content links to each other
- [ ] No duplicate anchor text for same link (vary it)
- [ ] Links are contextual (mentioned naturally in content)
- [ ] No orphaned pages (every page links somewhere, somewhere links to it)
```

---

## 🏗️ Internal Link Patterns by Business Type

### SaaS (Product-Focused)
```
Navigation Hub:
    ↓
- Product Overview ← Links from all pages
    ├─ Features (each major feature gets detailed page)
    ├─ Pricing
    ├─ Security/Compliance
    └─ Integrations

Blog Cluster Hub:
    ↓
- Complete Guide to [Software Type]
    ├─ Tutorial 1: Getting Started
    ├─ Tutorial 2: Advanced Features
    ├─ Case Study 1
    ├─ Industry-Specific Guide
    └─ Comparison: Our tool vs. Competitors
```

### Local Service Business (Location-Focused)
```
Services Hub:
    ↓
- How [Service] Works in [City]
    ├─ [Service] in [Neighborhood 1]
    ├─ [Service] in [Neighborhood 2]
    ├─ [Service] in [Neighborhood 3]
    └─ Emergency [Service] Available 24/7

About Hub:
    ↓
- Why Choose Us
    ├─ Our Team & Credentials
    ├─ Customer Reviews
    ├─ Service Areas
    └─ FAQ: [Service] Questions
```

### E-Commerce (Product-Focused)
```
Category Hub:
    ↓
- [Product Category] Buying Guide
    ├─ Brand Comparison: [Brand 1] vs [Brand 2]
    ├─ Price Range Guide
    ├─ Best Sellers in [Category]
    ├─ New Arrivals
    └─ Related Products: [Related Category]
```

---

## 📊 Anchor Text Best Practices

### ✅ GOOD Anchor Text Examples
```
Exact Match (keyword-focused):
- "best project management software"
- "local SEO for dentists"

Partial Match (keyword + variation):
- "project management tools for teams"
- "how to do local SEO"

Branded (business name):
- "HubSpot CRM features"
- "Learn more from [Your Company]"

Natural/Descriptive:
- "this comprehensive guide"
- "the related resource"
- "our detailed comparison"

LSI (Latent Semantic Indexing):
- Instead of "SEO" repeatedly, use: "search optimization", "Google ranking", "organic search"
```

### ❌ AVOID
```
Generic (wastes opportunity):
- "click here"
- "read more"
- "this article"

Keyword-stuffed (looks spammy):
- "best best best project management software for small business teams"

Misleading (damages trust):
- Link text doesn't match content (e.g., link text says "pricing" but goes to homepage)

Overly long:
- "Find out everything you need to know about enterprise project management tools"
  ↓ (Better): "enterprise project management tools"
```

---

## 🔗 Link Placement Strategy

### Rule of Thumb:
- **First link:** Within first 100-200 words
- **Then:** Link whenever contextually relevant
- **Frequency:** 1 internal link per 100-150 words
- **Maximum:** 8-10 internal links per page

### Content Section Linking Guide

```
INTRODUCTION
- Link to related pillar or guide
- Why: Sets context for reader

MAIN CONTENT (each H2)
- Link to related content within section
- Link to tools/resources mentioned
- Why: Supporting information

CONCLUSION
- Link to next step/related topic
- Link to main pillar or relevant guide
- Why: Guides user journey

SIDEBAR/CTA BOXES
- Link to major hub pages
- Link to conversion pages
- Why: Drives traffic to priorities
```

---

## 🗂️ Sitemap Organization

### Recommended URL Structure for Internal Linking

```
/
├─ /pricing
├─ /about
├─ /blog/
│  ├─ /blog/ (blog homepage = hub)
│  ├─ /blog/complete-guide-to-[topic]/
│  ├─ /blog/[subtopic-1]/
│  ├─ /blog/[subtopic-2]/
│  └─ /blog/[tutorial]/
├─ /resources/
│  ├─ /resources/templates/
│  ├─ /resources/checklist/
│  └─ /resources/tools/
└─ /[service-pages]/
```

**Benefit:** URL hierarchy reinforces internal linking hierarchy

---

## 📝 Schema Markup for Internal Linking

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Article Title",
  "url": "https://example.com/article",
  "author": { "@type": "Person", "name": "Author Name" },
  "datePublished": "2026-03-15",
  "dateModified": "2026-03-20",
  "isPartOf": {
    "@type": "Blog",
    "name": "Blog Name",
    "url": "https://example.com/blog"
  },
  "mainEntity": {
    "@type": "Article",
    "description": "Description"
  },
  "relatedLink": [
    "https://example.com/related-article-1",
    "https://example.com/related-article-2"
  ]
}
```

### Breadcrumb Schema (Improves Navigation & CTR)
```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://example.com"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Blog",
      "item": "https://example.com/blog"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Article Title",
      "item": "https://example.com/blog/article-title"
    }
  ]
}
```

---

## ✅ Internal Linking Audit Checklist

- [ ] **Clear information architecture** - User can understand site structure
- [ ] **Hub pages identified** - 3-5 main pages that should get most links
- [ ] **No orphaned pages** - Every page can be reached from homepage in 2-3 clicks
- [ ] **Strategic anchor text** - Mix of keywords, branded, and natural
- [ ] **Contextual linking** - Links feel natural, not forced
- [ ] **Consistent linking** - Main pillars linked consistently across pages
- [ ] **Breadcrumb navigation** - Users know where they are
- [ ] **Related content** - Each page links to 3-5 related resources
- [ ] **Not over-linked** - Fewer than 15 links per page
- [ ] **Schema markup** - BreadcrumbList, BlogPosting, or other relevant schema added

---

## 🎯 Quick Wins: Links to Add Immediately

1. **Homepage → Top 3 content hubs**
2. **Every blog post → Related pillar page**
3. **Pillar page → Each cluster page**
4. **Cluster pages ← Back to pillar**
5. **Related content → Each other** (cluster to cluster)
6. **Service pages → Related blog content**
7. **Sidebar/footer → Top money pages**
8. **About page → Relevant case studies**

---

## 🚀 Pro Tips

1. **Link generously to your best content** - Use it as an internal link hub.

2. **Update internal links when resharing content** - If you email a blog post, consider adding a link in a related article too.

3. **Keep track of link distribution** - Use a spreadsheet to track which pages link where.

4. **Test user journey** - Does the linking guide users toward your business goals?

5. **Avoid link silos** - Don't let certain content get isolated. Everything should link somewhere.

6. **Use analytics to inform linking** - If a page gets lots of traffic but low engagement, link to it more.

7. **Balance keyword anchors** - Too many exact-match keywords can look spammy. Mix it up.

---

**Implementation Time:** 1-2 hours to implement 20-30 strategic internal links

**Expected Impact:** 5-15% increase in internal link authority flow within 2 months

