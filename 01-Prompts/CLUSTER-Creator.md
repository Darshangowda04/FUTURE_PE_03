# 🎯 Content Cluster & Internal Linking Strategy Prompt

Use this prompt to create a strategic content clustering plan that improves SEO authority and user journey. Essential for scaling SEO efforts.

---

## 📚 What Is Content Clustering?

**Content Clustering** (also called "Topic Clusters" or "Pillar & Cluster Strategy") involves:
- Creating 1 **pillar page** (comprehensive, 3,000+ words on main topic)
- Creating 5-10 **cluster pages** (1,500-2,500 words on specific subtopics)
- Linking all cluster pages TO the pillar (and back to clusters)

**Why it works:**
- Google sees you as an authority on the topic
- Better ranking potential for all related keywords
- Improved user navigation & internal link juice flow
- 2-4x higher traffic from topically-related content

---

## 🎯 Cluster Creation Prompt

```
You are an expert SEO strategist specializing in content clustering. Create a comprehensive 
content cluster strategy for the following business.

---

PRIMARY TOPIC (Pillar): [Enter main business topic]
BUSINESS/INDUSTRY: [E.g., "SaaS project management tool", "Local plumbing service"]
TARGET AUDIENCE: [E.g., "Project managers at SMBs"]
LOCATION (if local): [E.g., "New York City" or "None"]
CURRENT CONTENT: [E.g., "None - starting fresh" or "5 existing blogs on related topics"]

---

REQUIREMENTS:

1. ANALYZE THE TOPIC:
   - Identify the main pillar topic (umbrella topic everyone searches for)
   - List 7-10 specific subtopics (cluster topics) that fall under the pillar
   - Ensure each cluster topic is distinct and provides unique value
   - Map keyword difficulty for each

2. CREATE CLUSTER MAP:
   - Pillar page title (1,000-word description of why it's perfect pillar)
   - List each cluster topic with:
     * Cluster title (3-5 words)
     * Primary keyword for that cluster
     * Search volume estimate
     * Keyword difficulty (Low/Medium/High)
     * Why this topic matters for the business
     * How it connects to the pillar

3. SUGGEST LINKING STRATEGY:
   - Pillar page → Which clusters link FROM pillar?
   - Cluster pages → Which other clusters link TO each other?
   - Secondary level linking → Any 3rd tier content?
   - Create an ASCII diagram showing the link structure

4. BUILD CONTENT ROADMAP:
   - Priority order (what to write first, why)
   - Timeline (e.g., "Week 1-2: Pillar + 2 clusters")
   - Recommended word counts for each piece
   - Estimated time to see results

5. INCLUDE FAQ MAPPING:
   - Which cluster answers which customer questions?
   - Related FAQ opportunities within each
   - How to structure FAQ schema for Google

---

OUTPUT FORMAT:

## [Main Topic] Content Cluster Strategy

### 1. Cluster Overview
- Main pillar topic description
- Total estimated traffic potential
- Why this cluster matters for [BUSINESS]

### 2. Pillar Page Details
**Title:** [Pillar H1]
**Keyword:** [Primary pillar keyword]
**Purpose:** [Why this is the "main" page]
**Content:** 3,000+ words covering all aspects

### 3. Cluster Pages (7-10 total)

**Cluster #1: [Topic Name]**
- Keyword: [Primary keyword]
- Link destination from pillar: Yes / No
- Clusters linking to this: [Other cluster #s]
- Why important: [1-2 sentences]

**Cluster #2: [Topic Name]**
...and so on

### 4. Link Architecture Diagram

[Create visual showing:] 
```
                 [PILLAR PAGE]
                      |
         ______________+_____________
        |      |      |      |      |
      [C1]   [C2]   [C3]   [C4]   [C5]
        |      |      |
      [C2]   [C3]   [C4]
```

### 5. Content Roadmap
Phase 1 (Weeks 1-2): Create pillar + clusters 1-2
Phase 2 (Weeks 3-4): Create clusters 3-5
Phase 3 (Weeks 5-8): Create clusters 6-10 + secondary links

### 6. Expected Outcomes
- Estimated total traffic (when complete): [X visitors/month]
- Primary competitive keywords ranking potential: [Clusters likely to rank for what keywords]
- Average time to see results: [X months]
```

---

## 💡 Example: Content Cluster for "SEO"

```
PILLAR PAGE: "The Complete SEO Guide for Small Businesses"
(Masters 50+ related keywords)

├─ CLUSTER 1: "On-Page SEO: How to Optimize Every Page"
│  └─ Links back to pillar
│  └─ Cross-links to: Technical SEO cluster
│
├─ CLUSTER 2: "Technical SEO: Server, Sitemap & Site Speed"
│  └─ Links back to pillar
│  └─ Cross-links to: On-Page cluster
│
├─ CLUSTER 3: "Link Building Strategies for Small Sites"
│  └─ Links back to pillar
│  └─ Mentions: How backlinks relate to on-page optimization
│
├─ CLUSTER 4: "Local SEO: How to Rank Near Me"
│  └─ Links back to pillar
│  └─ Cross-links to: Technical SEO (schema markup)
│
├─ CLUSTER 5: "SEO Tools: Best (Free & Paid) Platforms"
│  └─ Links back to pillar  
│  └─ References all other clusters
│
├─ CLUSTER 6: "SEO for E-Commerce: Product Page Optimization"
│  └─ Links back to pillar
│  └─ Deep links to: On-page & technical SEO
│
└─ CLUSTER 7: "SEO Metrics That Matter: Tracking Your Progress"
   └─ Links back to pillar
   └─ References all other clusters
```

---

## 🔗 Internal Linking Strategy

### Rule of Thumb: Link Juice Distribution

**Pillar page:** 
- Should link OUT to 1-2 cluster pages per paragraph
- Aim for 15-20 total outgoing internal links
- Use descriptive anchor text (not "click here")

**Cluster pages:**
- Should link BACK to pillar (1-2 times)
- Should cross-link to 1-2 related clusters
- Aim for 5-10 internal links total per page

### Anchor Text Best Practices

```
❌ BAD: "Click here for more info"
✅ GOOD: "Learn our on-page SEO strategies"

❌ BAD: "Blog post about technical SEO"
✅ GOOD: "Complete technical SEO guide"

❌ BAD: Exact keyword anchor too many times
✅ GOOD: Mix of exact keywords, branded, partial match, and natural
```

### Link Placement Strategy

1. **First internal link:** Place in first 100-200 words
2. **Context links:** Link when mentioning related topics
3. **Summary links:** Mention pillar in conclusion
4. **Related clusters:** Link at end with "Next: [Related Topic]"

---

## 📊 Cluster Ideas by Industry

### SaaS/Software:
- **Pillar:** "Complete Guide to [Your Software Type]"
- **Clusters:** Features, pricing comparison, how-tos, integrations, case studies, free alternatives, ROI calculator

### E-Commerce:
- **Pillar:** "Ultimate Shopping Guide for [Product Category]"
- **Clusters:** Buying guide, brand comparisons, industry trends, customer reviews, styling tips, maintenance, sales guides

### Local Service (Plumbing, Legal, Real Estate):
- **Pillar:** "[Service] in [City]: Complete Guide"
- **Clusters:** By area/neighborhood, by service type, emergency tips, cost guide, DIY vs. professional, licenses/credentials

### Blog/Editorial:
- **Pillar:** "The Complete [Topic] Guide"
- **Clusters:** Sub-topics, case studies, expert interviews, trend analysis, resource roundups, how-tos

---

## ✅ Pre-Execution Cluster Checklist

- [ ] **Pillar page chosen** - Main topic that encompasses 50+ related keywords
- [ ] **7-10 clusters identified** - Each is distinct with unique keyword
- [ ] **Keyword difficulty checked** - Mix of easy, medium, hard (not all hard)
- [ ] **User journey clear** - Clusters help customer journey (awareness → consideration → decision)
- [ ] **Linking architecture** - Pillar-to-cluster AND cluster-to-cluster links planned
- [ ] **Content roadmap** - Priority order decided
- [ ] **Time estimation** - Realistic timeline for execution
- [ ] **Competitor analysis** - Checked if competitors have similar clusters

---

## 🎯 Advanced Clustering: 3-Tier Strategy

For mature SEO strategies, create 3 tiers:

**Tier 1 - Main Pillar** (5,000+ words)
- "The Complete Guide to [Industry/Topic]"

**Tier 2 - Major Clusters** (2,000-3,000 words each)
- 5-7 major sub-topics
- All link to pillar

**Tier 3 - Sub-Clusters** (1,000-1,500 words each)
- 10-15 specific sub-topics
- Link to their parent Tier 2 cluster
- Also cross-link to Tier 2 clusters

**Example:**
```
Tier 1: Complete Guide to Content Marketing
├─ Tier 2: Content Strategy Basics
│  ├─ Tier 3: Audience research
│  ├─ Tier 3: Competitor analysis
│  └─ Tier 3: Buyer personas
├─ Tier 2: Content Creation
│  ├─ Tier 3: Blog writing
│  ├─ Tier 3: Video scripts
│  └─ Tier 3: Social media captions
└─ Tier 2: Content Distribution
   ├─ Tier 3: Email marketing
   ├─ Tier 3: Social media promotion
   └─ Tier 3: Guest posting
```

---

## 🚀 Pro Tips

1. **Start with the pillar** - It's the foundation. Get it right before clusters.

2. **Use search results** - Google clustering often naturally (look at related searches).

3. **Think user journey** - Clusters should support where customers are in their decision.

4. **Don't over-link** - More links ≠ better rankings. Link when relevant.

5. **Update together** - When you update the pillar, update key cluster links too.

6. **Monitor rankings** - Track which clusters rank best. Double down on what works.

7. **Plan for growth** - Leave room for additional clusters later.

---

**Next Steps:**
1. Create your cluster map using this prompt
2. Use OUTLINE-Generator.md for each pillar & cluster page
3. Use BLOG-Writer.md to write all content
4. Use INTERNAL-Link-Strategy.md to refine linking
5. Publish pillar first, then clusters
