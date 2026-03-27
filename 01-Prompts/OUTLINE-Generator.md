# 📑 SEO Blog Outline Generator Prompt

Use this prompt to create SEO-optimized outlines with proper H1-H3 structure and keyword placement strategy.

---

## 🎯 Prompt Template

```
You are an expert SEO content strategist. Create a comprehensive blog outline for an article 
targeting the following:

---

PRIMARY KEYWORD: [Enter main keyword]
SEARCH INTENT: [Informational/Transactional/Navigational]
TARGET AUDIENCE: [E.g., "Small business owners aged 25-45"]
BLOG LENGTH: [E.g., "2,500-3,500 words"]
BUSINESS TYPE: [E.g., "SaaS, E-commerce, Local Service"]
LOCATION (if applicable): [E.g., "None" or "New York City"]

ADDITIONAL CONTEXT:
- Key points to cover: [E.g., "Benefits, pricing comparison, implementation"]
- Competitor angle: [E.g., "More actionable, fewer fluff words"]
- Call-to-action focus: [E.g., "Free trial signup, book consultation"]

---

REQUIREMENTS:
1. Create an H1 title that includes the primary keyword naturally
2. Include 3-5 H2 sections with secondary keywords
3. Under each H2, include 2-4 H3 subsections
4. For each H3, provide a 1-2 sentence description of what should be covered
5. Suggest 3-5 relevant keywords to naturally integrate into each section
6. Highlight where key business benefits should be mentioned
7. Suggest placement for any CTAs (e.g., "Add CTA about free trial here")
8. Include an estimated word count for each section

OUTPUT FORMAT:
- Use clear markdown hierarchy (# H1, ## H2, ### H3)
- Add [KEYWORDS] in brackets showing what keywords to target in each section
- Add [WORD COUNT: XX] estimates for each section
- Add [CTA OPPORTUNITY] where conversions can be emphasized
- Add [INTERNAL LINK OPPORTUNITY: topic] for content cluster linking

TONE & STYLE:
- Professional yet conversational
- Benefit-focused (not feature-heavy)
- Include real examples where possible
- Break up dense information with listicles and bullets
- Ensure 70-80% Flesch Reading Ease score (8th-grade level)
```

---

## 💡 Example Usage

### Input:
```
PRIMARY KEYWORD: "how to start an e-commerce business"
SEARCH INTENT: Informational
TARGET AUDIENCE: Beginners, first-time entrepreneurs
BLOG LENGTH: 3,000 words
BUSINESS TYPE: E-commerce Platform/Software
LOCATION: None

ADDITIONAL CONTEXT:
- Key points to cover: Niche selection, platform choice, product sourcing, marketing basics
- Competitor angle: More practical steps, less theory
- Call-to-action focus: Free e-commerce course signup
```

### Expected Output:
```
# How to Start an E-Commerce Business: A Beginner's Step-by-Step Guide
[KEYWORDS: e-commerce business, start online store, how to start]
[WORD COUNT: 250-300]

## 1. Choose Your Niche (And Why It Matters)
[KEYWORDS: e-commerce niche, product niche selection, market research]
[WORD COUNT: 400-500]

### 1.1 What Is a Niche?
Brief explanation + why it's critical for beginners

### 1.2 How to Find a Profitable Niche
Step-by-step process with examples
[INTERNAL LINK OPPORTUNITY: "Market Research 101"]

### 1.3 Validating Your Niche Idea (Before You Invest)
Research methods, tools to use

## 2. Pick Your E-Commerce Platform
[KEYWORDS: best e-commerce platform, shopify vs woocommerce, platform comparison]
[WORD COUNT: 500-600]

### 2.1 Shopify vs. WooCommerce vs. BigCommerce
Comparison table with pros/cons
[CTA OPPORTUNITY: "Try our platform free for 14 days"]

...and so on
```

---

## 🚀 Advanced Options

### Option A: For Local SEO Targeting
```
Add to prompt:

LOCATION: [City Name]
LOCAL KEYWORDS: [E.g., "best pizza near me", "legal services in [city]"]

Add this to the output format:
- Include 1-2 sections specifically for local optimization
- Add [LOCAL ANGLE] markers where you should mention the specific city
- Suggest FAQ schema questions with local angle
```

### Option B: For Long-Form Pillar Pages (5,000+ words)
```
Add to prompt:

CONTENT TYPE: Pillar Page
CLUSTER TOPICS: [List 5-7 related blog topics that will link to this pillar]

Add this to the output format:
- Create 7-10 H2 sections instead of 3-5
- Add [CLUSTER LINK: topic] for each cluster article you'll create
- Suggest transitions that naturally link to cluster content
```

### Option C: For Video + Blog (Multimedia)
```
Add to prompt:

INCLUDES VIDEO: Yes
VIDEO PLACEMENT: [After H2: Introduction? Summary section? Throughout?]

Add this to the output format:
- Include [VIDEO SECTION] markers for where videos should be embedded
- Suggest video titles and key talking points
- Add transcript sections for SEO indexing
```

---

## ✅ Outline Checklist

Before moving to writing, verify your outline has:

- [ ] **H1 includes primary keyword** naturally (not forced)
- [ ] **4-6 H2 sections** for optimal depth
- [ ] **2-4 H3s per H2** for good structure
- [ ] **Secondary keywords** identified for each major section
- [ ] **Word count estimates** that add up to target length
- [ ] **CTA placement** marked (2-3 strategic spots)
- [ ] **Internal link opportunities** identified
- [ ] **Real examples or case studies** planned
- [ ] **FAQ section** planned (great for schema markup)
- [ ] **Visual opportunities** noted (data, infographics, etc.)

---

## 📊 SEO Optimization Notes

### Keyword Density Target:
- Primary keyword: 0.5-1.5% of total words
- Secondary keywords: 0.3-0.8% each

### Structure Psychology:
- First H2 should answer the question immediately
- Last H2 should include main CTA or summary
- Middle sections should build credibility & value

### Readability Targets:
- Flesch Reading Ease: 70-80 (8th-grade level)
- Average sentence: 14-16 words
- Average paragraph: 3-4 sentences
- Subheadings: Every 100-150 words

---

## 🎓 Pro Tips for Outliners

1. **Start with search results** - Look at top 5 Google results for your keyword. What sections do they include? Good outlines align with user expectations.

2. **Use the "Question-Answer" format** - Each H2 should answer a specific question. H3s should break it down further.

3. **Build authority gradually** - Intro → basics → advanced concepts → call-to-action

4. **Test keyword difficulty** - High difficulty? Make outline more comprehensive. Low difficulty? Can be shorter.

5. **Always leave room for data** - E.g., "[STAT GOES HERE]" allows you to add real research during writing phase

---

**Pro Tip:** Save this outline, then use the BLOG-Writer.md prompt with this outline as input. That's the most efficient workflow!
