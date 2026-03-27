# 📍 Local SEO Adapter Prompt

Use this prompt to adapt your blog content for local search optimization. Perfect for service-based businesses serving specific geographic areas.

---

## 🎯 Local SEO Prompt Template

```
You are a local SEO expert. Adapt the following blog post for local search optimization 
targeting specific geographic areas.

---

ORIGINAL CONTENT: [Paste existing blog or outline]
BUSINESS TYPE: [E.g., "Plumbing", "Personal injury law", "Dental"]
SERVICE/PRODUCT: [E.g., "Emergency plumbing repair"]
TARGET CITIES/AREAS: [List 3-10 cities/regions]
BUSINESS LOCATIONS: [Where the business actually operates]

---

LOCAL OPTIMIZATION REQUIREMENTS:

1. GEOGRAPHIC KEYWORD INTEGRATION:
   - Rewrite H1 to include primary city when relevant
   - Add [CITY NAME] to 2-3 H2 sections
   - Use "near me" variations (e.g., "plumbing near me in [City]")
   - Include regional terminology if different from national language
   - Add location-specific modifiers without awkwardness

2. LOCATION-SPECIFIC CONTENT:
   - Identify sections where city/location could be added naturally
   - Suggest local angles (e.g., "How [City] residents can...")
   - Add 1-2 location-specific examples or case studies
   - Include local market insights where relevant
   - Mention local regulations or requirements if applicable

3. LOCAL SCHEMA MARKUP:
   - Identify where local business schema should be added
   - Suggest LocalBusiness, Service, or other relevant schema
   - Include Address, Phone, Hours where relevant

4. LOCAL LINK OPPORTUNITIES:
   - Suggest citation opportunities (Google Business Profile, Yelp, etc.)
   - Identify local directories relevant to the industry
   - Recommend partnerships for cross-linking
   - Local event sponsorships or community tie-ins

5. CITY-BY-CITY VARIATIONS:
   - For "near me" content, create variations for 3-5 major target cities
   - Show how to adapt meta description by city
   - Suggest unique angles for each city (competition, demographics, etc.)

6. LOCAL REVIEW INTEGRATION:
   - Where should customer testimonials for [City] be added?
   - How to mention local awards/certifications?
   - Where to add "trusted by [X] people in [City]" type statements?

---

OUTPUT FORMAT:

## Original Content Analysis
- Which sections are geo-agnostic?
- Which sections should be location-specific?
- Where does the service area matter most?

## City-by-City Optimization

### Version 1: [City Name]
**H1 variation:** [H1 with city name]
**Meta description:** [160 char with city + keyword]
**Unique sections:**
- [H2 section specific to this city]
- [Local angle unique to this city]
- [Local example or case study]

[Repeat for each city]

## Local Schema Recommendations
```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "[Business Name]",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "[City]",
    "addressRegion": "[State]",
    "postalCode": "[ZIP]"
  }
}
```

## Citation Strategy
- Google Business Profile: [Recommendations]
- Industry directories: [Yelp, Angie's List, etc.]
- Local directories: [City-specific]
- Local partnerships: [Cross-linking opportunities]

## Multi-City Implementation Plan
- SEO benefit of creating city variations: [Expected ranking improvement]
- Recommended rollout: Phase 1 [Cities], Phase 2 [Cities]
- Internal linking between city versions: [How to structure]

---

SPECIAL CONSIDERATIONS FOR [BUSINESS TYPE]:
[Industry-specific local SEO tips]
```

---

## 💡 Implementation Examples

### Example 1: Emergency Plumbing Service

**Original Title:** "24-Hour Emergency Plumbing: What to Do First"

**Local Variations:**
- New York version: "24-Hour Emergency Plumbing in NYC: What to Do First"
- LA version: "Emergency Plumbing Services in Los Angeles: Step-by-Step Guide"
- Chicago version: "Emergency Plumbing in Chicago: Quick Response & Solutions"

**Local Content Additions:**

```
Original Paragraph:
"When a pipe bursts, time is critical. First, shut off the main water valve..."

NYC Version Addition:
"When a pipe bursts in a NYC apartment, time is critical. First, shut off the main water 
valve located typically in the basement or utility closet. If you live in a pre-war building 
in Manhattan, your shut-off may be in the cellar. Call [Your Company] - we're licensed by 
the NYC Department of Environmental Protection and can dispatch an emergency plumber to 
most Manhattan locations within 45 minutes."

LA Version Addition:
"When a pipe bursts in a Los Angeles home, time is critical. First, shut off the main water 
valve (usually in the front yard or garage). Given LA's older pipes in neighborhoods like 
Silver Lake and Los Feliz, burst pipes are common. We're licensed California plumbers with 
20+ years experience in LA's unique water systems. We can dispatch to Venice, Santa Monica, 
or West LA within 30 minutes."
```

### Example 2: Dental Implants (Multi-City)

**National Content:**
"Dental Implants: Complete Guide to Restoration"

**Local Variations:**

**Boston Version:**
- Title: "Dental Implants in Boston: Expert Implantologists in Cambridge & Brookline"
- Mentions: Local dental schools, neighborhood preferences
- Content: "Boston's cold winters cause tooth sensitivity in patients with old fillings, making implants ideal..."

**Denver Version:**
- Title: "Dental Implants in Denver: High-Altitude Considerations & Expert Care"
- Mentions: High altitude affects bone density, healing time
- Content: "Denver's high altitude (5,280 ft) means some patients experience slower healing..."

**Phoenix Version:**
- Title: "Affordable Dental Implants in Phoenix: Your Questions Answered"
- Mentions: Medicare recipients, retiree population
- Content: "Phoenix attracts retirees who often need implants. We work with Medicare and..."

---

## 🗺️ Local SEO Checklist for Blog Posts

### Structure
- [ ] **Geo-keyword in H1** (if applicable)
- [ ] **City name in first 100 words**
- [ ] **Local modifiers** in 2-3 H2 sections
- [ ] **Location-specific example** at least once
- [ ] **Local service area** clearly defined
- [ ] **Meta description** includes city + keyword

### Content
- [ ] **Local pain points** addressed
- [ ] **Local regulations/laws** mentioned if relevant
- [ ] **Local testimonials or case studies** included
- [ ] **Neighborhood/area-specific details** woven in
- [ ] **Local awards or certifications** highlighted
- [ ] **Community involvement** mentioned where relevant

### Technical
- [ ] **Local schema markup** added
- [ ] **Local business info** accurate (address, phone, hours)
- [ ] **Multiple city versions** created (if applicable)
- [ ] **Hreflang tags** added for multi-city content
- [ ] **City citations** verified (Google Business Profile, etc.)
- [ ] **Local links** included (city events, local press, etc.)

---

## 🎯 Local Content By Industry

### Real Estate Agent
**Original:** "How to Prepare Your Home for Showing"
**Local Angle:** "How to Prepare Your [Neighborhood] Home for Showing: Local Buyer Preferences"
- Include: Popular neighborhoods in your area, buyer demographics, seasonal market

### Dental Practice
**Original:** "Root Canal Treatment: What to Expect"
**Local Angle:** "Root Canal in [City]: What Patients Need to Know"
- Include: Insurance accepted locally, emergency hours, patient demographics who need root canals

### HVAC Service
**Original:** "Preparing Your AC for Summer"
**Local Angle:** "Preparing Your AC for Summer in [City]: Climate-Specific Tips"
- Include: Local climate patterns, common problems in your area, peak season timing

### Lawyer
**Original:** "What to Know About DUI Defense"
**Local Angle:** "DUI Defense in [City/State]: Local Laws and Your Rights"
- Include: State laws, local court procedures, specific penalties in your jurisdiction

### E-Commerce (Multiple Regions)
**Original:** "How to Shop for Winter Coats"
**Local Angle:** "Shopping for Winter Coats in [City]: Materials & Styles for Our Climate"
- Include: Local weather patterns, typical temperature ranges, style preferences

---

## 🔗 Multi-City Linking Strategy

### Option 1: Hub-and-Spoke (Recommended)
```
Main National Blog
    ↓
    ├─ City Page 1
    ├─ City Page 2
    ├─ City Page 3
    └─ City Page 4
    
All city pages link BACK to main + to each other
```

### Option 2: Separate Subdirectory
```
/blog/
  ├─ emergency-plumbing-guide/
  └─ local/
     ├─ emergency-plumbing-nyc/
     ├─ emergency-plumbing-la/
     └─ emergency-plumbing-chicago/
```

### Option 3: Single Page with City Selector (Advanced)
- Users select city
- Content updates dynamically
- Consider SEO impact (fewer pages = fewer keyword opportunities)
- Requires technical implementation

**Best for most businesses:** Option 1 (Hub-and-Spoke) - best SEO, easiest to manage.

---

## 📊 Local SEO Metrics to Track

- **Local pack rankings** - Do you appear in Google's "3-pack"?
- **City page rankings** - How do city-specific pages rank?
- **Local traffic %** - What percentage of traffic comes from target cities?
- **Map clicks** - Click-through rate from Google Maps
- **Call tracking** - Calls from each city (requires phone number tracking)
- **Review volume & rating** - Google Business Profile metrics
- **Citations** - How many local directory listings?

---

## 🚀 Pro Tips for Local Content

1. **Be specific** - "Serving New York City and surrounding areas" is vague. Name neighborhoods: "Manhattan, Brooklyn, Queens, Bronx, Westchester."

2. **Use local accent** - A Denver article can mention mountains, altitude, outdoor culture. Weave local personality in.

3. **Update regularly** - Local competition changes. Update local blogs every 6-12 months.

4. **Get reviews** - Local businesses with more reviews rank better. Ask satisfied customers in each city.

5. **Consistent citations** - Your business name, phone, address must be EXACT and consistent across all local directories.

6. **Local links** - Get mentioned in local news, blogs, community sites. These help local rankings.

7. **Local schema** - Most important technical element. Add it to every local page.

---

## 🎓 Schema.org Local Types

```json
// For service-based businesses (plumber, electrician, lawyer)
"@type": "ProfessionalService"

// For medical/dental practices
"@type": "MedicalBusiness" or "Dentist"

// For retail
"@type": "LocalBusiness"

// For E-commerce with local presence
"@type": "Store"

// For restaurants
"@type": "Restaurant"

// For real estate
"@type": "RealEstateAgent"
```

---

**Next Step:** After creating local content, use SEO-Checker.md to verify local optimization!
