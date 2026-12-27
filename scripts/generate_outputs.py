#!/usr/bin/env python3
"""
Generate 2027 Construction Lead-Generation Content Calendar outputs:
  - data/calendar-2027.csv
  - data/calendar-2027.json
  - calendar/construction-calendar-2027.ics
  - docs/data.js (so docs/index.html works both on GitHub Pages and offline via file://)
  - README.md (with up-to-date counts and full month-by-month posting tables)

Zero external dependencies (Python 3 standard library only).
"""

from __future__ import annotations

import csv
import datetime as dt
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = 2027

# Each tuple/dict defines one curated posting day in 2027.
# Fields:
#   date, event_name, category, region, priority, post_timing, content_type,
#   lead_gen_hook, cta_idea, best_time_ist, hashtags, notes
EVENTS: list[dict[str, str]] = [
    # --- JANUARY 2027 ---
    {
        "date": "2027-01-01",
        "event_name": "New Year's Day 2027",
        "category": "Festival",
        "region": "Pan-India / Global",
        "priority": "High",
        "post_timing": "1 day before + Event Day",
        "content_type": "Reel / Static Poster",
        "lead_gen_hook": "New year, new foundation. Turn your 2027 plot into your finished dream home.",
        "cta_idea": "Comment '2027' for our free Home Construction Roadmap & cost calculator.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#NewYear2027 #DreamHome2027 #HouseConstruction #BuildWithTrust #NewBeginnings",
        "notes": "Strong goal-setting mindset — pitch planning & booking Q1 soil tests.",
    },
    {
        "date": "2027-01-10",
        "event_name": "2027 Construction Cost Breakdown Campaign",
        "category": "Lead-Gen Campaign",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Single hero post + Story Q&A",
        "content_type": "Carousel (6–8 slides)",
        "lead_gen_hook": "What does it REALLY cost to build a 30x40 / 1,200 sq ft home in 2027? Itemized breakdown inside.",
        "cta_idea": "DM your plot size for a free ballpark estimate & BOQ template.",
        "best_time_ist": "07:00 PM",
        "hashtags": "#ConstructionCost2027 #HomeBuildingBudget #PerSqFtCost #TurnkeyConstruction",
        "notes": "Evergreen high-save educational post to capture early-year buyers.",
    },
    {
        "date": "2027-01-14",
        "event_name": "Lohri / Bhogi Pongal",
        "category": "Regional",
        "region": "North India / South India",
        "priority": "Medium",
        "post_timing": "Event Day (evening for Lohri, morning for Bhogi)",
        "content_type": "Static Poster / Reel",
        "lead_gen_hook": "Warm wishes on Lohri & Bhogi — letting go of old delays, welcoming new builds and bright spaces.",
        "cta_idea": "Share this wish & tap bio link to book a free site visit this week.",
        "best_time_ist": "05:30 PM",
        "hashtags": "#HappyLohri2027 #BhogiPongal #HarvestFestival #NewBeginnings #HomeBuilders",
        "notes": "Some families celebrate Lohri on the evening of Jan 13; check local audience.",
    },
    {
        "date": "2027-01-15",
        "event_name": "Makar Sankranti / Thai Pongal",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "2 days before teaser + Event Day wish",
        "content_type": "Reel / Static Poster",
        "lead_gen_hook": "As the sun turns north (Uttarayana), start your auspicious home-building journey with strong foundations.",
        "cta_idea": "Comment 'SANKRANTI' for a free Vastu floor-plan review & cost guide.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#MakarSankranti2027 #HappyPongal2027 #Uttarayana #BhoomiPuja #DreamHome",
        "notes": "Solar transit occurs late night on Jan 14 (9:14 PM IST); main celebration is Jan 15. Considered auspicious for new starts.",
    },
    {
        "date": "2027-01-26",
        "event_name": "Republic Day",
        "category": "National",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Event Day",
        "content_type": "Static Poster / Team Video",
        "lead_gen_hook": "Building stronger homes, building a stronger India — celebrating our engineers, architects, and site crews.",
        "cta_idea": "Soft CTA: Proud to build quality homes across [City]. Book a consultation in bio.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#RepublicDay2027 #BuildingIndia #IndianEngineers #QualityConstruction #Pride",
        "notes": "Keep tone respectful and pride-focused; avoid aggressive discount banners.",
    },
    # --- FEBRUARY 2027 ---
    {
        "date": "2027-02-01",
        "event_name": "Union Budget & Construction Impact Breakdown",
        "category": "Lead-Gen Campaign",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Same evening or next morning (Feb 2)",
        "content_type": "Carousel / Talking-Head Reel",
        "lead_gen_hook": "How Budget 2027 affects cement, steel, home loans & your house construction cost (explained in 60s).",
        "cta_idea": "Save this post & WhatsApp 'BUDGET' for our updated 2027 rate card.",
        "best_time_ist": "07:30 PM",
        "hashtags": "#UnionBudget2027 #RealEstateIndia #ConstructionCosts #HomeLoans #CivilEngineering",
        "notes": "Fast turnaround post builds huge authority and drives high-intent inquiries.",
    },
    {
        "date": "2027-02-11",
        "event_name": "Vasant Panchami / Saraswati Puja",
        "category": "Festival",
        "region": "Pan-India / North & East India",
        "priority": "Medium",
        "post_timing": "1 day before + Event Day",
        "content_type": "Static Poster / Carousel",
        "lead_gen_hook": "An auspicious day for wisdom, planning & design — smart blueprints build stress-free homes.",
        "cta_idea": "Book a free 30-minute architectural planning call this week.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#VasantPanchami2027 #SaraswatiPuja #SmartPlanning #HomeDesign #VastuTips",
        "notes": "Great moment to spotlight your design/architecture process.",
    },
    {
        "date": "2027-02-14",
        "event_name": "Valentine's Day (Love Where You Live)",
        "category": "Cultural",
        "region": "Global",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Before-After Reel / Carousel",
        "lead_gen_hook": "Forget flowers that fade — build a home you'll fall in love with every single day.",
        "cta_idea": "Tag your partner & save your favorite elevation style from this reel.",
        "best_time_ist": "11:00 AM",
        "hashtags": "#LoveWhereYouLive #DreamHome #HomeElevation #ModernHomes #InteriorDesign",
        "notes": "Playful, relatable hook that earns shares between couples planning homes.",
    },
    {
        "date": "2027-02-22",
        "event_name": "Summer Construction & Concrete Curing Guide",
        "category": "Seasonal",
        "region": "Pan-India",
        "priority": "Medium",
        "post_timing": "Single educational post + Story Poll",
        "content_type": "Carousel / Site Reel",
        "lead_gen_hook": "Temperatures are rising — skip these 4 curing mistakes and your slab could crack before handover.",
        "cta_idea": "Comment 'CURING' for our free Summer Site Quality Checklist PDF.",
        "best_time_ist": "06:30 PM",
        "hashtags": "#ConcreteCuring #ConstructionTips #CivilEngineer #SlabCasting #QualityCheck",
        "notes": "Peak dry-season construction period across most of India.",
    },
    # --- MARCH 2027 ---
    {
        "date": "2027-03-04",
        "event_name": "National Safety Day (India)",
        "category": "Industry",
        "region": "Pan-India",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Site Walkthrough Reel / Carousel",
        "lead_gen_hook": "Safety first on every site — how PPE, scaffolding checks & supervision protect both workers and your budget.",
        "cta_idea": "Want a builder who follows strict site standards? Book a live site visit.",
        "best_time_ist": "10:00 AM",
        "hashtags": "#NationalSafetyDay2027 #ConstructionSafety #SafeSite #QualityBuilders #India",
        "notes": "Also marks the start of National Safety Month — strong trust-builder.",
    },
    {
        "date": "2027-03-06",
        "event_name": "Maha Shivaratri",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "May Lord Shiva bless your family with strength, stability, and peace in every corner of your home.",
        "cta_idea": "Soft wish only — subtle brand logo & contact info in footer.",
        "best_time_ist": "08:00 AM",
        "hashtags": "#MahaShivaratri2027 #OmNamahShivaya #StrongFoundations #PeacefulHome",
        "notes": "Keep tone spiritual and dignified; avoid hard sales pitches.",
    },
    {
        "date": "2027-03-08",
        "event_name": "International Women's Day",
        "category": "Cultural",
        "region": "Global",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Team Spotlight Reel / Carousel",
        "lead_gen_hook": "Saluting the women architects, engineers, homeowners & site warriors shaping better spaces.",
        "cta_idea": "Tag a woman who leads design or inspires your dream home!",
        "best_time_ist": "10:00 AM",
        "hashtags": "#WomensDay2027 #WomenInConstruction #WomenArchitects #HomeDesign #BuildTogether",
        "notes": "Great for highlighting female team members or client testimonials.",
    },
    {
        "date": "2027-03-10",
        "event_name": "Eid-ul-Fitr (Ramzan Eid)",
        "category": "Festival",
        "region": "Pan-India / Global",
        "priority": "High",
        "post_timing": "1 day before + Event Day",
        "content_type": "Static Poster / Short Reel",
        "lead_gen_hook": "Eid Mubarak! Wishing your home endless warmth, laughter, prosperity, and togetherness.",
        "cta_idea": "Warm wish + subtle line: Planning a family home this year? Let's talk over coffee.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#EidMubarak2027 #EidUlFitr #BlessedHome #FamilyTogetherness #PeaceAndProsperity",
        "notes": "Tentative date — subject to moon sighting (confirm 1–2 days prior).",
    },
    {
        "date": "2027-03-21",
        "event_name": "Holika Dahan",
        "category": "Festival",
        "region": "North & West India",
        "priority": "Standard",
        "post_timing": "Event Evening",
        "content_type": "Story / Static Poster",
        "lead_gen_hook": "Burn away construction stress, hidden costs & delays — welcome transparent building.",
        "cta_idea": "Story poll: What's your #1 worry about building a house? (Cost / Delay / Quality)",
        "best_time_ist": "06:30 PM",
        "hashtags": "#HolikaDahan2027 #HoliEve #TransparentBuilding #NoHiddenCosts",
        "notes": "Great interactive teaser leading into Holi day.",
    },
    {
        "date": "2027-03-22",
        "event_name": "Holi (Festival of Colours)",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "1 day before teaser + Event Day",
        "content_type": "Reel / Static Poster",
        "lead_gen_hook": "Wishing you a joyful Holi! When your walls deserve the right colours — exterior & interior paint guide inside.",
        "cta_idea": "DM 'COLOUR' for our weather-proof exterior paint palette guide.",
        "best_time_ist": "09:30 AM",
        "hashtags": "#HappyHoli2027 #FestivalOfColours #HomeInteriors #ExteriorPaint #ColorfulHomes",
        "notes": "Natural tie-in for painting, cladding, facade & renovation leads.",
    },
    {
        "date": "2027-03-22",
        "event_name": "World Water Day",
        "category": "Industry",
        "region": "Global",
        "priority": "Standard",
        "post_timing": "Evening post (separate from Holi morning)",
        "content_type": "Carousel / Infographic",
        "lead_gen_hook": "Rainwater harvesting, sump sizing & greywater reuse — save up to 40% water in your new 2027 home.",
        "cta_idea": "Save this post for your architect & ask us about eco-friendly plumbing plans.",
        "best_time_ist": "06:00 PM",
        "hashtags": "#WorldWaterDay2027 #RainwaterHarvesting #SustainableHomes #GreenBuilding #WaterSaving",
        "notes": "Shares the date with Holi in 2027 — post in evening or shift to Mar 23.",
    },
    {
        "date": "2027-03-26",
        "event_name": "Good Friday",
        "category": "Festival",
        "region": "Pan-India / Global",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "Wishing you peace, grace, and reflection this Good Friday.",
        "cta_idea": "No sales pitch — respectful observance post only.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#GoodFriday2027 #PeaceAndGrace #Reflection",
        "notes": "Solemn religious day — avoid promotional offers or emojis that feel loud.",
    },
    {
        "date": "2027-03-28",
        "event_name": "Easter Sunday",
        "category": "Festival",
        "region": "Pan-India / Global",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "Happy Easter! Celebrating fresh starts, bright mornings, and joyful homes.",
        "cta_idea": "Soft CTA: Starting a home renovation or new build this spring? Reach out.",
        "best_time_ist": "09:30 AM",
        "hashtags": "#HappyEaster2027 #NewBeginnings #HomeSweetHome #SpringRenovation",
        "notes": "Good engagement with Christian and metro audiences.",
    },
    # --- APRIL 2027 ---
    {
        "date": "2027-04-01",
        "event_name": "New Financial Year (FY 2027–28) Kickoff",
        "category": "Lead-Gen Campaign",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Single campaign post + Story CTA",
        "content_type": "Carousel",
        "lead_gen_hook": "New financial year, smart investment! How to plan cashflow & stage-wise home-loan disbursements for construction.",
        "cta_idea": "Comment 'FINANCE' for our free Stage-wise Payment Schedule template.",
        "best_time_ist": "07:00 PM",
        "hashtags": "#FY2027 #HomeConstructionLoan #SmartInvestment #PaymentSchedule #BuildSmart",
        "notes": "Salaried & business buyers plan capital budgets in April.",
    },
    {
        "date": "2027-04-07",
        "event_name": "Ugadi / Gudi Padwa",
        "category": "Regional",
        "region": "South & West India (KA, AP, TS, MH)",
        "priority": "High",
        "post_timing": "2 days before teaser + Event Day wish",
        "content_type": "Reel / Static Poster",
        "lead_gen_hook": "New year, auspicious Bhoomi Puja! Celebrate Ugadi & Gudi Padwa by locking in your 2027 floor plan.",
        "cta_idea": "Free Vastu & 2D concept consultation for the first 10 bookings this week.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#Ugadi2027 #GudiPadwa2027 #BhoomiPuja #NewYearNewHome #VastuHomes",
        "notes": "Major peak inquiry window in Karnataka, Andhra, Telangana & Maharashtra.",
    },
    {
        "date": "2027-04-14",
        "event_name": "Baisakhi / Vishu",
        "category": "Regional",
        "region": "North India / Kerala",
        "priority": "High",
        "post_timing": "1 day before + Event Day",
        "content_type": "Static Poster / Reel",
        "lead_gen_hook": "Happy Baisakhi & Vishu! Wishing abundant prosperity and a strong new beginning for your family.",
        "cta_idea": "Celebrate Vishu/Baisakhi with a complimentary site evaluation — link in bio.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#Baisakhi2027 #HappyVishu2027 #SolarNewYear #Prosperity #NewHome",
        "notes": "Also Ambedkar Jayanti on the same date — schedule respectfully.",
    },
    {
        "date": "2027-04-14",
        "event_name": "Dr. B.R. Ambedkar Jayanti",
        "category": "National",
        "region": "Pan-India",
        "priority": "Standard",
        "post_timing": "Morning tribute post",
        "content_type": "Static Poster",
        "lead_gen_hook": "Remembering Dr. B.R. Ambedkar — architect of modern India's Constitution and champion of equality.",
        "cta_idea": "Respectful tribute only — no promo CTA.",
        "best_time_ist": "09:30 AM",
        "hashtags": "#AmbedkarJayanti2027 #BabasahebAmbedkar #ArchitectOfIndia",
        "notes": "Keep tone dignified and non-promotional.",
    },
    {
        "date": "2027-04-15",
        "event_name": "Rama Navami",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "May Lord Rama bless your home with harmony, integrity, and lasting strength.",
        "cta_idea": "Soft festive wish; highlight commitment to honest, timely construction.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#RamaNavami2027 #Integrity #StrongFoundations #BlessedHome",
        "notes": "Auspicious day for home-planning announcements in many families.",
    },
    {
        "date": "2027-04-19",
        "event_name": "Mahavir Jayanti",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "Wishing peace, harmony, and mindful living on Mahavir Jayanti.",
        "cta_idea": "Soft wish only — no hard sales pitch.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#MahavirJayanti2027 #PeaceAndHarmony #MindfulLiving",
        "notes": "Respectful observance post.",
    },
    {
        "date": "2027-04-20",
        "event_name": "Hanuman Jayanti",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "Strength, protection & resilience — just like the foundations we build for your family.",
        "cta_idea": "Soft wish + subtle contact info in footer.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#HanumanJayanti2027 #Strength #SafeHomes #ResilientDesign",
        "notes": "North Indian Chaitra Purnima reckoning; South India observes in Margashirsha/Vaishakha.",
    },
    {
        "date": "2027-04-22",
        "event_name": "Earth Day",
        "category": "Industry",
        "region": "Global",
        "priority": "High",
        "post_timing": "Event Day",
        "content_type": "Carousel / Infographic",
        "lead_gen_hook": "5 eco-friendly construction choices that cut your electricity bill by 30% (AAC blocks, cool roofs, cross-ventilation & solar prep).",
        "cta_idea": "Comment 'GREEN' for our Sustainable Home Checklist.",
        "best_time_ist": "06:30 PM",
        "hashtags": "#EarthDay2027 #GreenConstruction #EcoFriendlyHomes #AACBlocks #SustainableDesign",
        "notes": "Great authority post for modern homeowners who care about running costs.",
    },
    # --- MAY 2027 ---
    {
        "date": "2027-05-01",
        "event_name": "International Workers' Day / Labour Day",
        "category": "Industry",
        "region": "Pan-India / Global",
        "priority": "High",
        "post_timing": "Event Day",
        "content_type": "Heartfelt Video / Photo Carousel",
        "lead_gen_hook": "No blueprint becomes a home without the hands of our masons, carpenters, electricians & bar benders. Thank you!",
        "cta_idea": "Drop a heart in the comments for the builders who craft our cities.",
        "best_time_ist": "10:00 AM",
        "hashtags": "#LabourDay2027 #MayDay #ConstructionWorkers #HandsThatBuild #Gratitude",
        "notes": "Consistently one of the highest-engagement posts of the year for construction brands.",
    },
    {
        "date": "2027-05-09",
        "event_name": "Akshaya Tritiya",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "4 days before teaser + 1 day before + Event Day",
        "content_type": "Reel / Carousel / Static Poster",
        "lead_gen_hook": "Skip gold this Akshaya Tritiya — invest in an asset that lasts generations: your family's home.",
        "cta_idea": "Book your Bhoomi Puja / Construction Slot before May 9 & get a FREE 3D Elevation!",
        "best_time_ist": "08:00 AM",
        "hashtags": "#AkshayaTritiya2027 #BhoomiPuja #AuspiciousBeginning #DreamHome #InvestInHome",
        "notes": "Top-3 lead-gen festival of the year for residential builders & plot owners.",
    },
    {
        "date": "2027-05-09",
        "event_name": "Mother's Day",
        "category": "Cultural",
        "region": "Global",
        "priority": "Medium",
        "post_timing": "Event Day (afternoon/evening)",
        "content_type": "Emotional Reel / Static Poster",
        "lead_gen_hook": "A kitchen built around her comfort, a balcony for her morning tea — designing homes that care for Mom.",
        "cta_idea": "Share one feature your mom deserves in her dream home in the comments!",
        "best_time_ist": "05:00 PM",
        "hashtags": "#MothersDay2027 #KitchenDesign #HomeForMom #FamilyHome #ThoughtfulDesign",
        "notes": "Coincides with Akshaya Tritiya & Basava Jayanti in 2027 — space posts morning vs evening.",
    },
    {
        "date": "2027-05-09",
        "event_name": "Basava Jayanti",
        "category": "Regional",
        "region": "Karnataka / South India",
        "priority": "Standard",
        "post_timing": "Morning wish (if Karnataka audience)",
        "content_type": "Static Poster",
        "lead_gen_hook": "Kayakave Kailasa — work is worship. Remembering Basavanna's timeless message of honest craftsmanship.",
        "cta_idea": "Subtle brand sign-off; resonates deeply with Karnataka audiences.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#BasavaJayanti2027 #KayakaveKailasa #Karnataka #HonestWork",
        "notes": "Important regional observance in Karnataka.",
    },
    {
        "date": "2027-05-17",
        "event_name": "Eid-ul-Adha (Bakrid)",
        "category": "Festival",
        "region": "Pan-India / Global",
        "priority": "High",
        "post_timing": "1 day before + Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "Eid Mubarak! Wishing peace, gratitude, and joyful gatherings inside your home.",
        "cta_idea": "Warm festive greeting — no aggressive sales banner.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#EidUlAdha2027 #BakridMubarak #EidMubarak #PeaceAndHarmony",
        "notes": "Tentative date — subject to moon sighting.",
    },
    {
        "date": "2027-05-20",
        "event_name": "Buddha Purnima",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "Minimal, calm, sunlit spaces — wishing peace and clarity this Buddha Purnima.",
        "cta_idea": "Showcase a serene living room / courtyard design you built.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#BuddhaPurnima2027 #CalmSpaces #MinimalistHome #CourtyardDesign",
        "notes": "Nice tie-in to daylighting, ventilation & minimal architecture.",
    },
    {
        "date": "2027-05-25",
        "event_name": "Pre-Monsoon Waterproofing Audit Campaign",
        "category": "Lead-Gen Campaign",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Hero post + 2 follow-up stories",
        "content_type": "Reel (Problem → Fix)",
        "lead_gen_hook": "Rains arrive soon! 5 dampness & terrace leakage warning signs to fix RIGHT NOW before monsoon hits.",
        "cta_idea": "Book a Pre-Monsoon Roof & Wall Inspection — comment 'DRY' for details.",
        "best_time_ist": "07:00 PM",
        "hashtags": "#Waterproofing #PreMonsoonCheck #TerraceLeakage #HomeMaintenance #ConstructionTips",
        "notes": "Huge quick-win lead generator for renovation & waterproofing contractors.",
    },
    # --- JUNE 2027 ---
    {
        "date": "2027-06-05",
        "event_name": "World Environment Day",
        "category": "Industry",
        "region": "Global",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Carousel / Reel",
        "lead_gen_hook": "Green building isn't expensive — how solar orientation, fly-ash bricks & shaded balconies lower heat by 4°C.",
        "cta_idea": "Save this guide if you're designing a home for hot Indian summers.",
        "best_time_ist": "10:00 AM",
        "hashtags": "#WorldEnvironmentDay2027 #SustainableConstruction #GreenHomes #PassiveCooling",
        "notes": "Strong brand positioning post.",
    },
    {
        "date": "2027-06-15",
        "event_name": "Muharram (Day of Ashura)",
        "category": "Festival",
        "region": "Pan-India / Global",
        "priority": "Standard",
        "post_timing": "Event Day (solemn note only)",
        "content_type": "Minimal Static Poster",
        "lead_gen_hook": "Pause regular promotional posts; share a simple, respectful note of remembrance and peace.",
        "cta_idea": "No CTA / no sales promotion.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#Muharram2027 #Ashura #PeaceAndRemembrance",
        "notes": "Tentative date — subject to moon sighting. Solemn observance; skip sales promos.",
    },
    {
        "date": "2027-06-20",
        "event_name": "Father's Day",
        "category": "Cultural",
        "region": "Global",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Emotional Reel / Static Poster",
        "lead_gen_hook": "Dads quietly build our futures — build him the peaceful veranda, study, or retirement home he deserves.",
        "cta_idea": "Planning a home for your parents? DM us for senior-friendly floor-plan tips.",
        "best_time_ist": "11:00 AM",
        "hashtags": "#FathersDay2027 #SeniorFriendlyHome #RetirementHome #FamilyFirst #DreamHome",
        "notes": "Great emotional hook targeting NRIs & working professionals building for parents.",
    },
    {
        "date": "2027-06-28",
        "event_name": "Monsoon Construction Myths vs Facts",
        "category": "Seasonal",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Single educational post + Story Poll",
        "content_type": "Carousel (Myth vs Fact)",
        "lead_gen_hook": "Should you STOP construction during monsoon? Here's what you CAN (and shouldn't) do in the rain.",
        "cta_idea": "Comment 'MONSOON' for our free Rainy-Season Site Safety & Planning PDF.",
        "best_time_ist": "07:00 PM",
        "hashtags": "#MonsoonConstruction #ConstructionMyths #CivilEngineering #HomeBuildingIndia",
        "notes": "Addresses buyer hesitation directly so your July–Aug pipeline stays full!",
    },
    # --- JULY 2027 ---
    {
        "date": "2027-07-05",
        "event_name": "Rath Yatra (Puri)",
        "category": "Regional",
        "region": "East India / Pan-India",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "May Lord Jagannath guide your journey forward with strength, grace, and prosperity.",
        "cta_idea": "Soft festive greeting only.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#RathYatra2027 #JaiJagannath #Prosperity #Blessings",
        "notes": "Major observance in Odisha, Gujarat & across India.",
    },
    {
        "date": "2027-07-15",
        "event_name": "Monsoon Planning Campaign (Start Design Now!)",
        "category": "Lead-Gen Campaign",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Hero post + Weekly reminder stories",
        "content_type": "Talking-Head Reel / Carousel",
        "lead_gen_hook": "Smart builders use monsoon for paper & plans — finish approvals now so you break ground on Day 1 of post-monsoon!",
        "cta_idea": "Book a July Design Sprint: 2D Plans + Approvals + BOQ ready before Dasara.",
        "best_time_ist": "07:30 PM",
        "hashtags": "#PlanYourHome #ArchitecturalDesign #FloorPlan #ApprovalProcess #PostMonsoonBuild",
        "notes": "Bridges slow rainy-season leads directly into Q4 construction starts.",
    },
    {
        "date": "2027-07-18",
        "event_name": "Guru Purnima",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Static Poster / Carousel",
        "lead_gen_hook": "Grateful to the mentors, senior engineers & master masons who taught us that quality never cuts corners.",
        "cta_idea": "Tag a mentor or engineer who inspired your craft!",
        "best_time_ist": "09:00 AM",
        "hashtags": "#GuruPurnima2027 #EngineeringMentors #Craftsmanship #Gratitude",
        "notes": "Authenticity post showcasing your team's experience and ethics.",
    },
    {
        "date": "2027-07-28",
        "event_name": "Plot-to-Plan Pre-Festive Cost Estimator",
        "category": "Lead-Gen Campaign",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Hero post + DM automation prompt",
        "content_type": "Reel / Carousel",
        "lead_gen_hook": "Own a 20x30, 30x40, or 40x60 plot? Here's how many rooms, parking spots & budget you should plan for.",
        "cta_idea": "Comment your plot size (e.g., '30x40') and we'll DM a sample plan + cost range!",
        "best_time_ist": "07:00 PM",
        "hashtags": "#30x40HousePlan #40x60Plan #FloorPlanIdeas #HomeCostEstimate #PlotOwners",
        "notes": "One of the highest-converting lead-magnet formats in Indian residential construction.",
    },
    # --- AUGUST 2027 ---
    {
        "date": "2027-08-06",
        "event_name": "Nag Panchami",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "Wishing protection, prosperity, and harmony to every home on Nag Panchami.",
        "cta_idea": "Soft festive wish only.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#NagPanchami2027 #Blessings #Harmony",
        "notes": "Traditional kickoff to the big Indian festival season.",
    },
    {
        "date": "2027-08-13",
        "event_name": "Varalakshmi Vratam",
        "category": "Regional",
        "region": "South India (KA, AP, TS, TN)",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "May Goddess Lakshmi fill your home with abundance, peace, and joyful milestones.",
        "cta_idea": "Soft wish — ideal to showcase a warm pooja room interior you built.",
        "best_time_ist": "08:00 AM",
        "hashtags": "#VaralakshmiVratam2027 #PoojaRoomDesign #SouthIndia #Prosperity",
        "notes": "Very popular across Karnataka, Andhra, Telangana & Tamil Nadu.",
    },
    {
        "date": "2027-08-15",
        "event_name": "Independence Day",
        "category": "National",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Event Day",
        "content_type": "Team Reel / Static Poster",
        "lead_gen_hook": "Freedom from hidden costs, delays & poor quality. Proudly building a stronger, independent India.",
        "cta_idea": "Soft CTA: Happy 81st Independence Day from our entire team!",
        "best_time_ist": "08:30 AM",
        "hashtags": "#IndependenceDay2027 #15August #BuildingIndia #QualityFirst #JaiHind",
        "notes": "High reach national post; keep brand message dignified.",
    },
    {
        "date": "2027-08-15",
        "event_name": "Milad-un-Nabi (Eid-e-Milad)",
        "category": "Festival",
        "region": "Pan-India / Global",
        "priority": "Standard",
        "post_timing": "Event Day (separate from morning flag post)",
        "content_type": "Static Poster",
        "lead_gen_hook": "Wishing peace, compassion, and blessings to all on Eid-e-Milad.",
        "cta_idea": "Soft wish only — no promo offer.",
        "best_time_ist": "12:00 PM",
        "hashtags": "#EidEMilad2027 #MiladUnNabi #PeaceAndKindness",
        "notes": "Tentative date — subject to moon sighting. Shares date with Independence Day in 2027.",
    },
    {
        "date": "2027-08-17",
        "event_name": "Raksha Bandhan",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Static Poster / Reel",
        "lead_gen_hook": "A promise of protection that lasts a lifetime — just like strong RCC, proper waterproofing & a 10-year structural mindset.",
        "cta_idea": "Tag your sibling & share one childhood home memory below!",
        "best_time_ist": "09:30 AM",
        "hashtags": "#RakshaBandhan2027 #BuiltToProtect #FamilyHome #Memories",
        "notes": "Clever, warm analogy linking protection to structural durability.",
    },
    {
        "date": "2027-08-25",
        "event_name": "Krishna Janmashtami",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Static Poster / Reel",
        "lead_gen_hook": "Bringing joy, laughter & little footsteps into homes built with love. Happy Janmashtami!",
        "cta_idea": "Soft CTA: Dreaming of a home where your kids can grow freely? Talk to us.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#Janmashtami2027 #HappyJanmashtami #FamilyHome #KidsRoomDesign",
        "notes": "High family-emotion engagement.",
    },
    # --- SEPTEMBER 2027 ---
    {
        "date": "2027-09-04",
        "event_name": "Ganesh Chaturthi",
        "category": "Festival",
        "region": "Pan-India (Huge in MH, KA, AP, TS)",
        "priority": "High",
        "post_timing": "3 days before teaser + Event Day wish",
        "content_type": "Reel / Carousel / Static Poster",
        "lead_gen_hook": "Remove every obstacle to your dream home! Start your auspicious Bhoomi Puja & construction journey with Ganesha's blessings.",
        "cta_idea": "Book a free Site Visit this Ganesh Utsav & get a complimentary Vastu check.",
        "best_time_ist": "08:00 AM",
        "hashtags": "#GaneshChaturthi2027 #GanpatiBappaMorya #BhoomiPuja #NewBeginnings #DreamHome",
        "notes": "Major kickoff to the peak Q3–Q4 construction booking season!",
    },
    {
        "date": "2027-09-12",
        "event_name": "Onam (Thiruvonam)",
        "category": "Regional",
        "region": "Kerala / South India",
        "priority": "High",
        "post_timing": "1 day before + Event Day",
        "content_type": "Static Poster / Reel",
        "lead_gen_hook": "Happy Onam! Celebrating timeless courtyard homes, tiled roofs, warmth & togetherness.",
        "cta_idea": "Swipe for modern Kerala-inspired ventilation & verandah ideas.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#HappyOnam2027 #Thiruvonam #KeralaArchitecture #CourtyardHome #TraditionMeetsModern",
        "notes": "Huge engagement with Kerala, Bengaluru & NRI audiences.",
    },
    {
        "date": "2027-09-15",
        "event_name": "Engineers' Day (India)",
        "category": "Industry",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Event Day",
        "content_type": "Team Spotlight Reel / Behind-the-Scenes",
        "lead_gen_hook": "Remembering Sir M. Visvesvaraya — celebrating the civil & structural engineers who turn sketches into safe, lasting homes.",
        "cta_idea": "Meet our site engineers! Book a walkthrough of an active site near you.",
        "best_time_ist": "10:00 AM",
        "hashtags": "#EngineersDay2027 #SirMVisvesvaraya #CivilEngineering #StructuralSafety #TeamPride",
        "notes": "Prime authority day to spotlight qualifications, steel checking & supervision!",
    },
    {
        "date": "2027-09-17",
        "event_name": "Vishwakarma Puja",
        "category": "Industry",
        "region": "Pan-India (Huge in North, East & Construction Sector)",
        "priority": "High",
        "post_timing": "1 day before + Event Day",
        "content_type": "Site Celebration Reel / Photo Carousel",
        "lead_gen_hook": "Honouring Lord Vishwakarma — the divine architect — and our craftsmen, tools & machines that bring every home to life.",
        "cta_idea": "Real photos from our active sites & team pooja. DM to start your build with us!",
        "best_time_ist": "09:00 AM",
        "hashtags": "#VishwakarmaPuja2027 #DivineArchitect #ConstructionTeam #Craftsmanship #BuildersOfIndia",
        "notes": "THE signature cultural day for construction companies, workshops & contractors.",
    },
    {
        "date": "2027-09-24",
        "event_name": "Post-Monsoon Excavation & Kickoff Campaign",
        "category": "Lead-Gen Campaign",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Hero post + Countdown Stories",
        "content_type": "Carousel / Site Reel",
        "lead_gen_hook": "Skies are clearing! Why October–February is the BEST window in India to start excavation & RCC structure.",
        "cta_idea": "Only [X] Q4 foundation slots open — comment 'START' for your timeline & quote.",
        "best_time_ist": "07:00 PM",
        "hashtags": "#PostMonsoon #Excavation #BuildIn2027 #ConstructionSlots #TurnkeyBuilders",
        "notes": "Creates honest urgency right before Navratri & Dasara.",
    },
    {
        "date": "2027-09-30",
        "event_name": "Sharad Navratri Begins (Ghatasthapana)",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "1 day before + Day 1",
        "content_type": "Static Poster / Reel",
        "lead_gen_hook": "9 nights of strength, celebration & new starts — count down your dream home blueprint during Navratri!",
        "cta_idea": "Navratri Special: Book your consultation between Sep 30 – Oct 9 for a free soil-test report credit.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#Navratri2027 #SharadNavratri #Ghatasthapana #AuspiciousStart #DreamHome",
        "notes": "Kick off a 9-day mini-series (e.g., 9 home-building tips or 9 elevation ideas) for massive reach!",
    },
    # --- OCTOBER 2027 ---
    {
        "date": "2027-10-02",
        "event_name": "Gandhi Jayanti",
        "category": "National",
        "region": "Pan-India",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "Clean sites, honest materials, transparent pricing — inspired by timeless values of truth and simplicity.",
        "cta_idea": "Respectful note highlighting clean, responsible construction sites.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#GandhiJayanti2027 #CleanSite #Integrity #SwachhBharat #HonestBuilders",
        "notes": "Tie-in to Swachh/clean jobsite culture works well without selling.",
    },
    {
        "date": "2027-10-04",
        "event_name": "World Architecture Day & World Habitat Day",
        "category": "Industry",
        "region": "Global",
        "priority": "High",
        "post_timing": "Event Day",
        "content_type": "Portfolio Carousel / 3D-vs-Real Reel",
        "lead_gen_hook": "3D render vs finished reality! How great architecture maximizes light, airflow & every square foot of your plot.",
        "cta_idea": "Which elevation is your favorite — 1, 2, or 3? Comment & get its layout idea!",
        "best_time_ist": "06:30 PM",
        "hashtags": "#WorldArchitectureDay2027 #WorldHabitatDay #3DElevation #BeforeAndAfter #ArchitectureIndia",
        "notes": "First Monday of October — showcase your best completed work.",
    },
    {
        "date": "2027-10-07",
        "event_name": "Durga Ashtami (Maha Ashtami)",
        "category": "Festival",
        "region": "Pan-India / East India",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "Shubho Ashtami! Wishing strength, warmth & joyful celebrations across every home.",
        "cta_idea": "Soft festive wish — high engagement in East, North & metro India.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#DurgaAshtami2027 #MahaAshtami #ShubhoAshtami #DurgaPuja2027",
        "notes": "Key peak of Durga Puja celebrations.",
    },
    {
        "date": "2027-10-08",
        "event_name": "Maha Navami",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Medium",
        "post_timing": "Event Day",
        "content_type": "Static Poster / Site Story",
        "lead_gen_hook": "Shubho Navami! Celebrating dedication, teamwork & blessing the hands and tools that build.",
        "cta_idea": "Share behind-the-scenes site Ayudha Puja prep on Stories (TN/AP observe Ayudha Puja Oct 8).",
        "best_time_ist": "09:00 AM",
        "hashtags": "#MahaNavami2027 #AyudhaPuja #Navratri2027 #Blessings",
        "notes": "Tamil Nadu & Andhra Pradesh often celebrate Ayudha Puja on Navami (Oct 8).",
    },
    {
        "date": "2027-10-09",
        "event_name": "Dasara / Dussehra (Vijayadashami) & Ayudha Puja",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "3 days before teaser + Event Day wish + Next-day follow-up",
        "content_type": "Reel / Carousel / Static Poster",
        "lead_gen_hook": "Victory of good over evil — and the most auspicious day to sign your dream home plan & start fresh!",
        "cta_idea": "Lock in your Vijayadashami / Dasara booking slot — FREE 2D Plan + Vastu Review this week.",
        "best_time_ist": "08:00 AM",
        "hashtags": "#HappyDasara2027 #Dussehra2027 #Vijayadashami #AyudhaPuja #AuspiciousStart",
        "notes": "TOP-3 lead-gen festival in India (especially Karnataka/South India!). Note Ayudha Puja regional overlap (Oct 8–9).",
    },
    {
        "date": "2027-10-18",
        "event_name": "Karwa Chauth",
        "category": "Regional",
        "region": "North & West India",
        "priority": "Standard",
        "post_timing": "Event Evening",
        "content_type": "Static Poster",
        "lead_gen_hook": "A terrace designed for moonlit moments & lifelong memories. Wishing couples a joyful Karwa Chauth!",
        "cta_idea": "Soft tie-in showcasing a rooftop terrace / pergola design.",
        "best_time_ist": "05:30 PM",
        "hashtags": "#KarwaChauth2027 #TerraceDesign #RooftopPergola #MoonlitHome",
        "notes": "Great showcase opportunity for rooftop/terrace projects.",
    },
    {
        "date": "2027-10-20",
        "event_name": "World of Concrete India 2027 (Oct 20–22)",
        "category": "Industry",
        "region": "Pan-India (Mumbai / NESCO)",
        "priority": "Medium",
        "post_timing": "Opening day + takeaway recap post",
        "content_type": "Carousel / Reel",
        "lead_gen_hook": "Staying ahead of concrete tech, admixtures & formwork — 3 innovations making 2027 homes stronger & faster.",
        "cta_idea": "DM us if you want modern construction tech built into your project.",
        "best_time_ist": "11:00 AM",
        "hashtags": "#WorldOfConcreteIndia #ConcreteTech #ModernConstruction #StructuralQuality #Mumbai",
        "notes": "Major annual trade expo (Oct 20–22, 2027 at Bombay Exhibition Centre, Mumbai).",
    },
    {
        "date": "2027-10-27",
        "event_name": "Dhanteras",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "2 days before teaser + Event Day",
        "content_type": "Reel / Carousel",
        "lead_gen_hook": "This Dhanteras, invest in lasting wealth — a well-built home grows in value AND comfort for decades.",
        "cta_idea": "Start your Griha Pravesh countdown! Comment 'WEALTH' for our 2027–28 cost guide.",
        "best_time_ist": "09:00 AM",
        "hashtags": "#Dhanteras2027 #InvestInHome #Prosperity #DiwaliWeek #DreamHome",
        "notes": "Peak Diwali-week buying sentiment across residential & commercial clients.",
    },
    {
        "date": "2027-10-29",
        "event_name": "Diwali / Deepavali (Lakshmi Puja)",
        "category": "Festival",
        "region": "Pan-India / Global",
        "priority": "High",
        "post_timing": "4 days before teaser + Eve + Event Day wish",
        "content_type": "Hero Video / Handover Reel / Static Poster",
        "lead_gen_hook": "May every diya light up a home built with love, trust & lasting craftsmanship. Happy Deepavali!",
        "cta_idea": "Feature a glowing completed home handover + soft CTA: Celebrate Diwali 2028 in YOUR new home — let's plan now!",
        "best_time_ist": "09:00 AM",
        "hashtags": "#HappyDiwali2027 #Deepavali2027 #FestivalOfLights #DreamHome #HomeHandover",
        "notes": "#1 biggest festive engagement & lead-gen moment of the entire year.",
    },
    {
        "date": "2027-10-30",
        "event_name": "Govardhan Puja",
        "category": "Festival",
        "region": "North & West India",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Static Poster / Story",
        "lead_gen_hook": "Gratitude, protection & abundance — warm wishes on Govardhan Puja.",
        "cta_idea": "Soft festive wish; share client Diwali photos from delivered homes.",
        "best_time_ist": "09:30 AM",
        "hashtags": "#GovardhanPuja2027 #Annakut #FestiveSeason #BlessedHomes",
        "notes": "Keeps festive brand warmth alive right after Diwali.",
    },
    {
        "date": "2027-10-31",
        "event_name": "Bhai Dooj",
        "category": "Festival",
        "region": "Pan-India / North & West India",
        "priority": "Standard",
        "post_timing": "Event Day",
        "content_type": "Static Poster",
        "lead_gen_hook": "Celebrating sibling bonds and the homes that bring families back together every year.",
        "cta_idea": "Soft wish — great closing post to Diwali week.",
        "best_time_ist": "10:00 AM",
        "hashtags": "#BhaiDooj2027 #FamilyBond #HomeIsWhereFamilyIs #FestiveVibes",
        "notes": "End of the 5-day Diwali festival cycle.",
    },
    # --- NOVEMBER 2027 ---
    {
        "date": "2027-11-01",
        "event_name": "Kannada Rajyotsava",
        "category": "Regional",
        "region": "Karnataka",
        "priority": "High",
        "post_timing": "Event Day",
        "content_type": "Static Poster / Reel",
        "lead_gen_hook": "Happy Kannada Rajyotsava! Proudly designing & building quality homes across Namma Karnataka.",
        "cta_idea": "Local pride post + Kannada caption version for maximum shares!",
        "best_time_ist": "08:30 AM",
        "hashtags": "#KannadaRajyotsava2027 #NammaKarnataka #BengaluruBuilders #Mysuru #Karnataka",
        "notes": "Essential regional post if serving Bengaluru / Mysuru / Karnataka (also Kerala Piravi / Andhra / Haryana / MP Formation Day!).",
    },
    {
        "date": "2027-11-04",
        "event_name": "Chhath Puja (Surya Shashthi)",
        "category": "Regional",
        "region": "North & East India (Bihar, UP, JH)",
        "priority": "Medium",
        "post_timing": "Event Day (evening Arghya)",
        "content_type": "Static Poster",
        "lead_gen_hook": "Wishing every family warmth, health, and abundance on the auspicious occasion of Chhath Puja.",
        "cta_idea": "Warm festive greeting — resonates strongly with workers & clients from North/East India.",
        "best_time_ist": "04:30 PM",
        "hashtags": "#ChhathPuja2027 #SuryaShashthi #Blessings #Gratitude",
        "notes": "4-day festival spans Nov 2–5, 2027; main evening Arghya is Nov 4.",
    },
    {
        "date": "2027-11-11",
        "event_name": "World Quality Day",
        "category": "Industry",
        "region": "Global",
        "priority": "High",
        "post_timing": "Event Day",
        "content_type": "Site Proof Reel / Checklist Carousel",
        "lead_gen_hook": "7 quality tests we NEVER skip on site (cube test, slump test, TMT grade, waterproofing pond test & more).",
        "cta_idea": "Comment 'QUALITY' to download our 25-Point Construction Handover Checklist.",
        "best_time_ist": "07:00 PM",
        "hashtags": "#WorldQualityDay2027 #QualityConstruction #CubeTest #StructuralQuality #NoShortcuts",
        "notes": "2nd Thursday of November — powerhouse trust-builder for high-ticket turnkey leads!",
    },
    {
        "date": "2027-11-14",
        "event_name": "Guru Nanak Jayanti (Gurpurab)",
        "category": "Festival",
        "region": "Pan-India",
        "priority": "Medium",
        "post_timing": "Event Day (morning)",
        "content_type": "Static Poster",
        "lead_gen_hook": "Honest living, selfless service & shared prosperity — warm wishes on Guru Nanak Jayanti.",
        "cta_idea": "Soft wish only — no promo banner.",
        "best_time_ist": "08:30 AM",
        "hashtags": "#GuruNanakJayanti2027 #Gurpurab #HonestLiving #Peace",
        "notes": "Respectful community greeting.",
    },
    {
        "date": "2027-11-14",
        "event_name": "Children's Day",
        "category": "Cultural",
        "region": "Pan-India",
        "priority": "Standard",
        "post_timing": "Event Day (afternoon)",
        "content_type": "Carousel / Static Poster",
        "lead_gen_hook": "Designing safe, playful kids' rooms & rounded corners where little imaginations grow big.",
        "cta_idea": "Save these 4 child-safe home design tips!",
        "best_time_ist": "04:00 PM",
        "hashtags": "#ChildrensDay2027 #KidsRoomDesign #SafeHomes #FamilyLiving",
        "notes": "Shares date with Guru Nanak Jayanti in 2027 — space morning vs afternoon.",
    },
    {
        "date": "2027-11-22",
        "event_name": "Winter Construction & Handover Readiness Tips",
        "category": "Seasonal",
        "region": "Pan-India",
        "priority": "Medium",
        "post_timing": "Single educational post",
        "content_type": "Carousel / Reel",
        "lead_gen_hook": "Best weather for finishing, painting & tilework! Check these 5 pre-handover snag items before you collect keys.",
        "cta_idea": "DM 'SNAG' for our free Pre-Handover Inspection Sheet.",
        "best_time_ist": "06:30 PM",
        "hashtags": "#HomeHandover #SnagList #FinishingWork #InteriorDesign #WinterBuild",
        "notes": "High save rate among homeowners nearing completion.",
    },
    # --- DECEMBER 2027 ---
    {
        "date": "2027-12-10",
        "event_name": "Lock Your 2028 Construction Rate Campaign",
        "category": "Lead-Gen Campaign",
        "region": "Pan-India",
        "priority": "High",
        "post_timing": "Hero post + 2 reminder stories",
        "content_type": "Talking-Head Reel / Carousel",
        "lead_gen_hook": "Material & labour rates typically revise every January. Book your agreement in December to lock 2027 rates for Q1 2028!",
        "cta_idea": "WhatsApp 'LOCK2028' — limited 5 turnkey slots left at current pricing.",
        "best_time_ist": "07:00 PM",
        "hashtags": "#Construction2028 #LockYourRate #SmartPlanning #TurnkeyBuilders #SaveMoney",
        "notes": "One of the strongest Q4 urgency offers (only use real pricing policies!).",
    },
    {
        "date": "2027-12-20",
        "event_name": "Christmas Week Home Showcase & Warm Interiors",
        "category": "Lead-Gen Campaign",
        "region": "Pan-India / Global",
        "priority": "Medium",
        "post_timing": "5 days before Christmas",
        "content_type": "Reel / Carousel",
        "lead_gen_hook": "Warm lighting, cozy living rooms & festive spaces — 4 design touches that make guests say WOW every December.",
        "cta_idea": "Comment 'LIGHT' for our ambient home-lighting layout guide.",
        "best_time_ist": "07:00 PM",
        "hashtags": "#FestiveInteriors #HomeLighting #CozyHomes #ChristmasDecor #LivingRoomDesign",
        "notes": "Builds excitement leading into Christmas Day.",
    },
    {
        "date": "2027-12-25",
        "event_name": "Christmas Day",
        "category": "Festival",
        "region": "Pan-India / Global",
        "priority": "High",
        "post_timing": "2 days before teaser + Event Day wish",
        "content_type": "Reel / Static Poster",
        "lead_gen_hook": "May your home be filled with warmth, laughter, love & bright lights this Christmas! Merry Christmas!",
        "cta_idea": "Soft CTA: Wishing you peace & joy — let's build your next chapter together in 2028!",
        "best_time_ist": "09:00 AM",
        "hashtags": "#MerryChristmas2027 #Christmas2027 #HomeForTheHolidays #WarmSpaces #JoyfulHomes",
        "notes": "High reach pan-India & global festive day — pair with a cozy evening exterior/interior shot.",
    },
    {
        "date": "2027-12-31",
        "event_name": "New Year's Eve — 2027 Recap & 2028 Slots Open",
        "category": "Lead-Gen Campaign",
        "region": "Pan-India / Global",
        "priority": "High",
        "post_timing": "Event Day (afternoon/evening)",
        "content_type": "Highlight Reel (Before → After Montage)",
        "lead_gen_hook": "[X] homes delivered, [Y] sq ft built, [Z] happy families in 2027. Thank you for trusting us — 2028 bookings are NOW OPEN!",
        "cta_idea": "Ready to break ground in 2028? Tap bio link to book your free January site visit.",
        "best_time_ist": "06:00 PM",
        "hashtags": "#2027Recap #HappyNewYear2028 #ThankYouClients #HomesDelivered #BuildWithUs",
        "notes": "Year-end social proof reel — converts warm followers who watched you all year.",
    },
]

CSV_FIELDS = [
    "date",
    "day_of_week",
    "month",
    "event_name",
    "category",
    "region",
    "priority",
    "post_timing",
    "content_type",
    "lead_gen_hook",
    "cta_idea",
    "best_time_ist",
    "hashtags",
    "notes",
]

MONTH_NAMES = [
    "",
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]


def enrich_events(raw: list[dict[str, str]]) -> list[dict[str, str]]:
    enriched: list[dict[str, str]] = []
    for item in raw:
        d = dt.date.fromisoformat(item["date"])
        if d.year != YEAR:
            raise ValueError(f"Expected year {YEAR}, got {item['date']} for {item['event_name']}")
        row = {
            "date": item["date"],
            "day_of_week": d.strftime("%A"),
            "month": d.strftime("%B"),
            "event_name": item["event_name"],
            "category": item["category"],
            "region": item["region"],
            "priority": item["priority"],
            "post_timing": item["post_timing"],
            "content_type": item["content_type"],
            "lead_gen_hook": item["lead_gen_hook"],
            "cta_idea": item["cta_idea"],
            "best_time_ist": item["best_time_ist"],
            "hashtags": item["hashtags"],
            "notes": item["notes"],
        }
        enriched.append(row)
    enriched.sort(key=lambda r: (r["date"], 0 if r["priority"] == "High" else 1 if r["priority"] == "Medium" else 2, r["event_name"]))
    return enriched


def write_csv(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def write_json(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "title": "2027 Construction Lead-Generation Content Calendar",
        "year": YEAR,
        "timezone": "Asia/Kolkata (IST)",
        "total_events": len(rows),
        "generated_on": dt.date.today().isoformat(),
        "events": rows,
    }
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_docs_js(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "title": "2027 Construction Lead-Generation Content Calendar",
        "year": YEAR,
        "timezone": "Asia/Kolkata (IST)",
        "total_events": len(rows),
        "events": rows,
    }
    js = "window.CALENDAR_2027_DATA = " + json.dumps(payload, indent=2, ensure_ascii=False) + ";\n"
    path.write_text(js, encoding="utf-8")


def ics_escape(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace(";", r"\;")
        .replace(",", r"\,")
        .replace("\r\n", r"\n")
        .replace("\n", r"\n")
    )


def fold_ics_line(line: str, limit: int = 75) -> str:
    # RFC 5545 line folding by UTF-8 octet length.
    encoded = line.encode("utf-8")
    if len(encoded) <= limit:
        return line
    chunks: list[str] = []
    cur = ""
    cur_len = 0
    for ch in line:
        ch_len = len(ch.encode("utf-8"))
        max_len = limit if not chunks else limit - 1
        if cur_len + ch_len > max_len:
            chunks.append(cur)
            cur = ch
            cur_len = ch_len
        else:
            cur += ch
            cur_len += ch_len
    if cur:
        chunks.append(cur)
    return "\r\n ".join(chunks)


def write_ics(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    dtstamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//construction-content-calendar-2027//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:2027 Construction Content Calendar",
        "X-WR-CALDESC:Festival, industry, and lead-generation posting dates for construction businesses (2027).",
        "X-WR-TIMEZONE:Asia/Kolkata",
    ]

    for idx, row in enumerate(rows, start=1):
        d = dt.date.fromisoformat(row["date"])
        d_next = d + dt.timedelta(days=1)
        priority_tag = {"High": "[HIGH]", "Medium": "[MED]", "Standard": "[STD]"}[row["priority"]]
        summary = f"{priority_tag} {row['event_name']}"
        description = (
            f"Category: {row['category']} | Region: {row['region']}\n"
            f"Priority: {row['priority']} | Post Timing: {row['post_timing']}\n"
            f"Format: {row['content_type']} | Best Time (IST): {row['best_time_ist']}\n\n"
            f"Lead-Gen Hook: {row['lead_gen_hook']}\n"
            f"CTA Idea: {row['cta_idea']}\n\n"
            f"Hashtags: {row['hashtags']}\n"
            f"Notes: {row['notes']}"
        )
        uid = f"event-{row['date'].replace('-', '')}-{idx:03d}@construction-calendar-2027"
        lines.extend([
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{dtstamp}",
            f"DTSTART;VALUE=DATE:{d.strftime('%Y%m%d')}",
            f"DTEND;VALUE=DATE:{d_next.strftime('%Y%m%d')}",
            fold_ics_line(f"SUMMARY:{ics_escape(summary)}"),
            fold_ics_line(f"DESCRIPTION:{ics_escape(description)}"),
            fold_ics_line(f"CATEGORIES:{ics_escape(row['category'])}"),
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ])

        # Add a prep/teaser reminder 3 days before High-priority festivals
        if row["priority"] == "High" and row["category"] in {"Festival", "Regional"}:
            prep_date = d - dt.timedelta(days=3)
            if prep_date.year == YEAR:
                prep_next = prep_date + dt.timedelta(days=1)
                prep_uid = f"prep-{prep_date.strftime('%Y%m%d')}-{idx:03d}@construction-calendar-2027"
                prep_summary = f"[PREP] Design & schedule: {row['event_name']} ({d.strftime('%b %d')})"
                prep_desc = (
                    f"3-day prep reminder for {row['event_name']} on {row['date']} ({row['day_of_week']}).\n"
                    f"Finalize graphic/reel, caption, and CTA.\n\n"
                    f"Suggested Hook: {row['lead_gen_hook']}\n"
                    f"Suggested CTA: {row['cta_idea']}"
                )
                lines.extend([
                    "BEGIN:VEVENT",
                    f"UID:{prep_uid}",
                    f"DTSTAMP:{dtstamp}",
                    f"DTSTART;VALUE=DATE:{prep_date.strftime('%Y%m%d')}",
                    f"DTEND;VALUE=DATE:{prep_next.strftime('%Y%m%d')}",
                    fold_ics_line(f"SUMMARY:{ics_escape(prep_summary)}"),
                    fold_ics_line(f"DESCRIPTION:{ics_escape(prep_desc)}"),
                    "CATEGORIES:Prep Reminder",
                    "TRANSP:TRANSPARENT",
                    "END:VEVENT",
                ])

    lines.append("END:VCALENDAR")
    path.write_text("\r\n".join(lines) + "\r\n", encoding="utf-8")


def md_escape(text: str) -> str:
    return text.replace("|", r"\|")


def write_readme(rows: list[dict[str, str]], path: Path) -> None:
    by_month: dict[int, list[dict[str, str]]] = defaultdict(list)
    counts = defaultdict(int)
    for row in rows:
        m = int(row["date"][5:7])
        by_month[m].append(row)
        counts[row["priority"]] += 1

    high_count = counts["High"]
    med_count = counts["Medium"]
    std_count = counts["Standard"]
    total = len(rows)

    prep_count = sum(
        1
        for r in rows
        if r["priority"] == "High"
        and r["category"] in {"Festival", "Regional"}
        and (dt.date.fromisoformat(r["date"]) - dt.timedelta(days=3)).year == YEAR
    )

    sections: list[str] = []
    for m in range(1, 13):
        m_rows = by_month[m]
        if not m_rows:
            continue
        lines = [
            f"### {MONTH_NAMES[m]} 2027 ({len(m_rows)} posting days)",
            "",
            "| Date | Day | Event / Campaign | Region | Priority | Format | Lead-Gen Hook |",
            "| :--- | :--- | :--- | :--- | :---: | :--- | :--- |",
        ]
        for r in m_rows:
            badge = {"High": "🔥 High", "Medium": "⭐ Medium", "Standard": "• Standard"}[r["priority"]]
            d_short = dt.date.fromisoformat(r["date"]).strftime("%b %d")
            day_short = r["day_of_week"][:3]
            lines.append(
                f"| **{d_short}** | {day_short} | {md_escape(r['event_name'])} | {md_escape(r['region'])} | {badge} | {md_escape(r['content_type'])} | {md_escape(r['lead_gen_hook'])} |"
            )
        sections.append("\n".join(lines))

    readme = f"""# 2027 Construction Lead-Generation Content Calendar

An open, reusable **2027 social media posting calendar** built specifically for **construction companies, residential builders, contractors, civil engineers, architects, and renovation firms**.

It maps out **{total} key posting days** across 2027 — major Indian & global festivals (Sankranti, Ugadi, Holi, Eid, Akshaya Tritiya, Ganesh Chaturthi, Onam, Vishwakarma Puja, Dasara, Diwali, Christmas & more), regional observances, industry days, and seasonal lead-generation campaigns — with **lead-gen hooks, CTAs, formats, and hashtags** ready to copy.

> **Open for everyone:** Fork, download, import into Google Calendar / Notion / Canva, or share with any builder, marketer, or agency who needs a 2027 calendar. Licensed under [MIT](LICENSE).

---

## At a Glance

| Metric | Count |
| :--- | :---: |
| Total curated posting days (Jan–Dec 2027) | **{total}** |
| 🔥 High-priority lead-gen / major festival days | **{high_count}** |
| ⭐ Medium-priority engagement & regional days | **{med_count}** |
| • Standard observance & awareness days | **{std_count}** |
| Auto-generated 3-day `[PREP]` reminders in `.ics` | **{prep_count}** |

---

## Quick Start — Use It Your Way

| I want to... | Use this file |
| :--- | :--- |
| **Add to Google Calendar / Apple Calendar / Outlook** | Import [`calendar/construction-calendar-2027.ics`](calendar/construction-calendar-2027.ics) |
| **Open in Excel / Google Sheets / Notion / Canva Bulk Create** | Import [`data/calendar-2027.csv`](data/calendar-2027.csv) |
| **Connect to n8n / Zapier / Make / custom scripts** | Use [`data/calendar-2027.json`](data/calendar-2027.json) |
| **Browse, filter & copy hooks interactively** | Open [`docs/index.html`](docs/index.html) (or enable GitHub Pages on `/docs`) |
| **Grab ready-made captions & WhatsApp DM scripts** | Read [`templates/caption-templates.md`](templates/caption-templates.md) |
| **Customize dates & regenerate all files** | Edit [`scripts/generate_outputs.py`](scripts/generate_outputs.py) and run `python3 scripts/generate_outputs.py` |

### Import into Google Calendar (30 seconds)
1. Download [`calendar/construction-calendar-2027.ics`](calendar/construction-calendar-2027.ics) (click **Raw** → **Save As**).
2. Open [Google Calendar](https://calendar.google.com) → **Settings (⚙️)** → **Import & export**.
3. Upload `construction-calendar-2027.ics` into a new calendar named **2027 Construction Posts**.

### Enable Interactive Web Viewer on GitHub Pages (Optional)
1. In your GitHub fork, open **Settings → Pages**.
2. Set **Source** to **Deploy from a branch**, branch `main`, folder `/docs`.
3. Visit your live filterable calendar URL!

---

## The 3-Post Festival Lead-Gen Playbook

For **High-priority** festivals (Sankranti, Ugadi, Akshaya Tritiya, Ganesh Chaturthi, Dasara, Diwali, Christmas):
1. **3 days before (Prep Reminder):** Post a teaser reel/story — *"Planning to start your home around [Festival]? Book a free site visit before [Date]."*
2. **Festival Day:** Post a warm, branded wish + **soft CTA** (link to cost guide, Vastu check, or WhatsApp consultation).
3. **1–2 days after:** Share a follow-up offer, active-site proof, or client handover testimonial to convert warm inquiries.

For **solemn observances** (Good Friday, Muharram, Ambedkar Jayanti, Gandhi Jayanti): keep posts respectful with **no sales pitches or discount banners**.

---

## Full 2027 Posting Calendar (Month by Month)

> **Date Accuracy Note:**
> - **Makar Sankranti / Thai Pongal (2027):** Sun enters *Makara Rashi* on the night of Jan 14, 2027 (9:14 PM IST), so the primary celebration falls on **Friday, Jan 15, 2027**.
> - **Islamic holidays** (*Eid-ul-Fitr, Eid-ul-Adha, Muharram, Milad-un-Nabi*) are marked tentative and depend on local moon sighting.
> - **Regional variations:** Some festivals (like *Ayudha Puja* on Oct 8 vs Oct 9, *Lohri* Jan 13 vs Jan 14, or *Hanuman Jayanti*) vary by state/panchang — adjust for your local audience!

{chr(10).join(s + chr(10) for s in sections)}

---

## Repository Structure

```text
construction-content-calendar-2027/
├── README.md                              # Full 2027 overview & month-by-month tables
├── LICENSE                                # MIT License (free to use, modify & share)
├── CONTRIBUTING.md                        # How to add regional festivals or fix dates
├── calendar/
│   └── construction-calendar-2027.ics     # Import into Google / Apple / Outlook Calendar
├── data/
│   ├── calendar-2027.csv                  # Excel / Google Sheets / Notion / Canva CSV
│   └── calendar-2027.json                 # Structured JSON for automations & apps
├── docs/
│   ├── index.html                         # Standalone filterable web calendar (GitHub Pages)
│   └── data.js                            # Auto-generated offline JS data bundle
├── templates/
│   └── caption-templates.md               # Copy-paste captions & WhatsApp/DM reply scripts
└── scripts/
    └── generate_outputs.py                # Single source of truth (zero dependencies)
```

---

## Contributing & Customizing

Spotted a missing regional festival (e.g., Bihu, Pongal sub-days, local construction expos) or want to contribute regional-language captions? Check [CONTRIBUTING.md](CONTRIBUTING.md) and open a Pull Request!

To regenerate all files after editing `scripts/generate_outputs.py`:
```bash
python3 scripts/generate_outputs.py
```

---

## License

Released under the [MIT License](LICENSE) — free for personal and commercial use by any builder, contractor, agency, or marketer. A ⭐ star helps other construction teams find it!
"""
    path.write_text(readme, encoding="utf-8")


def main() -> None:
    rows = enrich_events(EVENTS)
    write_csv(rows, ROOT / "data" / "calendar-2027.csv")
    write_json(rows, ROOT / "data" / "calendar-2027.json")
    write_docs_js(rows, ROOT / "docs" / "data.js")
    write_ics(rows, ROOT / "calendar" / "construction-calendar-2027.ics")
    write_readme(rows, ROOT / "README.md")
    print(f"Generated outputs for {len(rows)} events in {YEAR}:")
    print(f"  - data/calendar-2027.csv")
    print(f"  - data/calendar-2027.json")
    print(f"  - docs/data.js")
    print(f"  - calendar/construction-calendar-2027.ics")
    print(f"  - README.md")


if __name__ == "__main__":
    main()
