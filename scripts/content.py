# -*- coding: utf-8 -*-
"""Single source of truth for the accessible Student Voices 2025 edition.

All deliverables (Markdown, HTML, PDF) are generated from the data below so the
verbatim text, quotes, chart figures, and image alt text never drift apart.

Fidelity rules (this is qualitative research — words matter):
  * Participant quotes are transcribed VERBATIM, including informal phrasing,
    ellipses, bracketed clarifications [like this], and the source's own
    spelling (e.g. "I was apart of this project").
  * Numbers are transcribed exactly; nothing is invented or recomputed.
  * Editorial additions (this accessible re-creation, the alt-text policy,
    chart rebuilds) are disclosed in EDITORIAL_NOTE and docs/ACCESSIBILITY.md.

Block model — section bodies are ordered lists of (kind, payload) tuples:
  ("p",     "markdown text")            researcher narrative; may contain **bold**
  ("h",     "Sub-heading")              a sub-heading within a section
  ("quote", {"text","by","feature"})    a participant quote rendered as a callout
                                        by: attribution or None; feature: large box
  ("photo", "photo_key")                a photovoice photo (see PHOTOS manifest)
"""
from __future__ import annotations

# --------------------------------------------------------------------------- #
# Document metadata
# --------------------------------------------------------------------------- #
META = {
    "title": "Student Voices",
    "year": "2025",
    "subtitle": "Student Voices 2025 Report",
    "tagline": "Connect to your power.",
    "lede": (
        "A youth empowerment project of Impact Sac — Sacramento students as "
        "“teen experts,” connected to the people with the resources to act."
    ),
    "publisher": "University of California, Davis · Centers for Violence Prevention",
    "partner": "Impact Sac",
    "lang": "en",
    "description": (
        "Accessible edition of the Impact Sac Student Voices 2025 Report — a "
        "qualitative summary of what Sacramento-area young people said about "
        "violence, substance use, mental health, and what it takes to build "
        "safer, healthier communities."
    ),
    "keywords": [
        "Student Voices", "Impact Sac", "UC Davis Centers for Violence Prevention",
        "youth", "violence prevention", "mental health", "Sacramento", "public health",
    ],
    "impact_sac_url": "https://impactsac.org",
    "cvp_url": "https://cvp.ucdavis.edu",
    "source_event_date": "February 12, 2025",
    "suggested_citation": (
        "Aubel AJ, Lund J, Brown D, James D, Marshall S, Talbot J, Vandenberge A, "
        "Kravitz-Wirtz N. Impact Sac Student Voices Report, 2025. Sacramento, "
        "California: University of California, Davis; 2026."
    ),
}

# Brand palette (mirrors the Canva original). Hex lives in CSS; names here let
# content reference theme accents semantically.
ACCENTS = ("teal", "purple", "terracotta")

# --------------------------------------------------------------------------- #
# "What is Student Voices?" (cover interior)
# --------------------------------------------------------------------------- #
ABOUT = {
    "heading": "What is Student Voices?",
    "intro": [
        ("p",
         "On February 12, 2025, more than 100 young people and dozens of local "
         "leaders and decisionmakers, including elected officials, law enforcement, "
         "public health professionals, and community service providers, came "
         "together for Student Voices, a youth empowerment project of Impact Sac. "
         "Student Voices is designed to engage Sacramento-area students as “teen "
         "experts” and connect them to people in positions of influence who "
         "collectively have the resources to enact positive, youth-centered "
         "solutions to teen health, safety, and wellness issues."),
        ("p",
         "This report provides a qualitative summary of the insights, inspirations, "
         "and priorities lifted up by young people through small group discussions "
         "about their lived experiences with violence, substance use, and mental "
         "health and what it takes to create healthier and safer environments. "
         "Discussions were facilitated by researchers from the UC Davis Centers for "
         "Violence Prevention and other adult stakeholders with the goal of "
         "leveraging youth wisdom to identify the activities and services necessary "
         "for young people, families, and communities to thrive."),
    ],
    "about_impact_sac": {
        "heading": "About Impact Sac",
        "body": (
            "Impact Sac is a youth empowerment organization in Sacramento whose "
            "mission is to connect people to power."
        ),
        "link_label": "impactsac.org",
        "url": "https://impactsac.org",
    },
    "about_cvp": {
        "heading": "About UC Davis Centers for Violence Prevention",
        "body": (
            "UC Davis Centers for Violence Prevention is a multi-disciplinary "
            "program of research and policy development focused on the causes, "
            "consequences, and prevention of violence and innovations in community "
            "and public safety."
        ),
        "link_label": "cvp.ucdavis.edu",
        "url": "https://cvp.ucdavis.edu",
    },
}

# --------------------------------------------------------------------------- #
# Background (pp. 4–5)
# --------------------------------------------------------------------------- #
BACKGROUND = {
    "heading": "Background",
    "blocks": [
        ("p",
         "Student Voices creates space for Sacramento-area young people to share "
         "lived experiences, identify community strengths, and articulate "
         "youth-driven solutions related to violence, mental health, substance use, "
         "and community safety."),
        ("p",
         "Through these discussions, young people demonstrated not only acute "
         "awareness of the harms affecting their schools and communities, but also "
         "thoughtful reflections on what safety, healing, connection, and "
         "opportunity should look like in their daily lives. Youth described "
         "navigating environments shaped by worry about shootings, lockdowns, and "
         "persistent concerns about safety. One student reflected that violence can "
         "leave young people “scared to just walk down the streets at night or even "
         "during the day,” adding that it “leaves a mark on all of us, a scar.”"),
        ("p",
         "Young people also connected their experiences and perceptions of wellbeing "
         "to broader national and sociopolitical dynamics, including media coverage "
         "of mass shootings, anti-LGBTQ+ rhetoric, immigration enforcement, and "
         "institutional mistrust. Even when violence had not occurred directly in "
         "their own schools or neighborhoods, youth noted how national events and "
         "public discourse may still contribute to ongoing worry, fear, and "
         "uncertainty."),
        ("quote", {"text":
         "…it might not have happened to us or hit us close to home, but the fact "
         "that it's happened in, like, the nation is enough to scare students, "
         "enough to instill fear in parents…", "by": None, "feature": True}),
        ("p",
         "Yet young people consistently emphasized that violence and fear should not "
         "define their environments or futures, instead underscoring the importance "
         "of trusted relationships, supportive spaces, and opportunities that help "
         "youth build confidence, purpose, and belonging. As one student explained:"),
        ("quote", {"text":
         "School shouldn't be a place where people fight…school is literally your "
         "second home.", "by": None, "feature": True}),
        ("p",
         "Youth repeatedly called for proactive, trauma-responsive, and non-punitive "
         "supports that invest in young people before crises occur, including "
         "mentorship, volunteer and internship opportunities, accessible mental "
         "health resources, and alternative crisis response models centered on "
         "authentic relationships with youth that foster trust and create credible "
         "avenues for prevention and de-escalation. Others highlighted the "
         "importance of opportunities to explore future pathways, interests, and "
         "passions that help young people envision positive futures for themselves "
         "and their communities:"),
        ("quote", {"text":
         "…hav[ing] people who support you to the point where you feel confident in "
         "yourself. Because if you know you're good, you don't have to, like, prove "
         "it to others that you're good enough ‘cause you know you're good enough.",
         "by": None, "feature": True}),
        ("p",
         "Together, the stories shared at Student Voices articulate a comprehensive "
         "vision of safety rooted not only in the absence of violence, but in the "
         "presence of opportunity, belonging, care, and sustained investment in "
         "young people and their communities."),
    ],
    "research": {
        "heading": "Empowering Youth Through Research",
        "blocks": [
            ("p",
             "Over the eight weeks preceding this report's release, five “youth "
             "researchers” worked alongside the UC Davis team to review themes, help "
             "interpret findings, and identify priorities. Through this process, "
             "youth received foundational training in research, participatory "
             "inquiry, and data interpretation while contributing to ongoing "
             "reflection on the past year's Student Voices findings and preparation "
             "for future events by helping identify questions and issues that should "
             "be explored in future discussions. Biographies of all five youth "
             "researchers can be found in the Youth Researcher Biographies section."),
            ("p",
             "The youth researchers deepened interpretation of the 2025 Student "
             "Voices findings by highlighting ideas they felt adults often overlook "
             "or misunderstand, offering context and framing grounded in lived "
             "experience, and elevating concepts that felt most important to young "
             "people's everyday realities."),
            ("p",
             "As a part of this process, youth researchers participated in a "
             "“photovoice” activity, a process that uses photography and guided "
             "reflection to document, interpret, and communicate lived experiences "
             "and community conditions through the lens of young people themselves. "
             "Some of their photographs and reflections are woven throughout this "
             "report to help further ground the findings in youths' lived realities."),
            ("p",
             "Through this deeper engagement, youth researchers reinforced the "
             "importance of not only hearing young people's perspectives, but "
             "meaningfully involving them in understanding and communicating about "
             "their needs, and shaping responses intended to support their wellbeing "
             "and safety. Across these reflections, young people repeatedly returned "
             "to the idea that adults often make assumptions about what youth need "
             "without directly asking them, and emphasized that these findings should "
             "meaningfully inform how schools, organizations, and communities invest "
             "in youth wellbeing and safety in ways that better reflect young "
             "people's lived realities and priorities."),
            ("h", "Youth researchers' reflections on the process:"),
            ("quote", {"text":
             "Throughout this experience, I learned how important research, "
             "communication, and student perspectives are when discussing real "
             "issues that affect young people...This project allowed me to grow more "
             "confident in sharing my perspective while continuing to develop skills "
             "that I hope to use in both college and my future career.",
             "by": "Jayden", "feature": False}),
            ("quote", {"text":
             "I was apart of this project because I am passionate about helping "
             "others and I know how it feels to need something so specific from a "
             "community or people and not be able to have it. What makes a person "
             "feel most sane is when they are truly understood, and that is the first "
             "step into change.", "by": "Samaria", "feature": False}),
        ],
    },
}

# --------------------------------------------------------------------------- #
# Key Takeaways (p. 6)
# --------------------------------------------------------------------------- #
TAKEAWAYS = [
    {"num": 1, "quote": "There's always a reason",
     "desc": "Youth emphasize the need for trauma-responsive approaches that address the root causes of harm"},
    {"num": 2, "quote": "I'm not heard until it actually happens",
     "desc": "Youth want proactive, relationship-centered responses that match the situation and prevent problems from escalating"},
    {"num": 3, "quote": "Not everyone has that perfect life",
     "desc": "Young people want to be seen and treated as whole, multi-layered individuals"},
    {"num": 4, "quote": "People have these stereotypes",
     "desc": "Youth recognize racism as both a driver of violence and a form of violence"},
    {"num": 5, "quote": "You need to be open to new ideas",
     "desc": "Youth value open-mindedness, opportunities for self-expression, and inclusive environments"},
    {"num": 6, "quote": "I think you have to balance it out",
     "desc": "Youth seek balance between online connection and offline spaces that support their growth"},
]

# --------------------------------------------------------------------------- #
# Theme summaries (pp. 8–19)
# --------------------------------------------------------------------------- #
THEMES = [
    {   # ---- Theme 1 ----
        "num": 1, "accent": "teal",
        "title": "There's always a reason",
        "subtitle": "Youth emphasize the need for trauma-responsive approaches that address the root causes of harm",
        "blocks": [
            ("p",
             "Young people consistently emphasize that violence, substance use, and "
             "other harmful behaviors do not occur in isolation, but are shaped by "
             "broader experiences such as racism, family stress, unmet mental health "
             "needs, poverty, and limited access to support. Rather than relying on "
             "punitive responses to teen behavior that leave little room for dialogue "
             "or mutual understanding, youth called for responses that seek to "
             "understand why behaviors happen and address root causes before harm "
             "escalates—approaches grounded in asking ‘what happened to you?’ rather "
             "than simply ‘what's wrong with you?’"),
            ("quote", {"text":
             "You could always tell someone not to do drugs, but you can't stop how "
             "their life affects them wanting to do drugs. Like, you could keep "
             "telling someone, drugs are bad, drugs do this to your body. But that's "
             "not gonna change the fact that they think that the drug is helping them "
             "forget what they're trying to forget.", "by": None, "feature": True}),
            ("quote", {"text":
             "Instead of always trying to discipline a child, try to help them "
             "sometimes. A lot of people, they just get in trouble for what they do, "
             "but there's always a reason.", "by": None, "feature": False}),
            ("quote", {"text":
             "The students that do end up hurting people in school are hurt, [they] "
             "have been through something and they probably didn't know where to go. "
             "They probably didn't have anybody to talk to about it. And I feel like "
             "we should just offer more, like, resources…", "by": None, "feature": False}),
            ("p",
             "Many students described substance use as something that can emerge in "
             "response to stress, emotional pain, trauma, or lack of support, "
             "particularly when young people feel they have nowhere else to turn."),
            ("quote", {"text":
             "[Drugs] make them feel better about whatever is happening. It numbs it. "
             "People don't wanna keep having to rethink or re-feel. But our parents "
             "don't want us to go to therapy 'cause they don't believe in it. They "
             "don't wanna take us to the doctor 'cause they either can't have "
             "insurance or they just don't qualify for it. So, what are we supposed "
             "to do? Drugs are there. It's easy to get, it's easy to buy.",
             "by": None, "feature": True}),
            ("p",
             "At the same time, youth did not frame substance use, violence, or other "
             "harmful behaviors solely as coping responses or aim to excuse harm "
             "altogether. They instead emphasized the importance of accountability, "
             "consequences, and helping young people understand the seriousness and "
             "impacts of their actions. Rather than choosing between punishment or no "
             "accountability, youth highlighted the need for more trusted adults, "
             "accessible counseling, and safe spaces where they feel comfortable "
             "asking for and receiving help."),
            ("quote", {"text":
             "I feel like counselors, just in general, are a really good idea; just "
             "more counselors, more people talking to kids who are getting in fights, "
             "making sure that it doesn't happen and just preventing it from "
             "happening in the first place.", "by": None, "feature": False}),
            ("quote", {"text":
             "I think there should be a program to sit them [young people] down and "
             "have a talk with them and, like, ask them, ‘Why you did that?’ Like, "
             "hear their thoughts, like, why they're doing this. Like, what's "
             "happening that is, like, affecting them like that. Yeah. Like, a lot of "
             "people, like, don't ask them, but maybe they're doing it for a reason. "
             "They're not just doing it for no reason, but there is like a reason "
             "behind it. And I think the reason should be heard.",
             "by": None, "feature": False}),
            ("p",
             "Together, these perspectives reflect young people's desire for "
             "balanced, trauma-responsive approaches that combine accountability with "
             "support, honest conversation, and meaningful opportunities for healing "
             "and connection."),
            ("photo", "photo-pinboards"),
        ],
    },
    {   # ---- Theme 2 ----
        "num": 2, "accent": "purple",
        "title": "I'm not heard until it actually happens",
        "subtitle": "Youth want proactive, relationship-centered responses that match the situation and prevent problems from escalating",
        "blocks": [
            ("p",
             "Young people feel that the adults and systems meant to keep them "
             "healthy and safe, including police, school resource officers (SROs), "
             "teachers, school staff, and parents, too often respond only after "
             "situations escalate rather than intervening earlier to prevent harm "
             "from occurring in the first place."),
            ("quote", {"text":
             "I feel like teachers, they just don't take it serious until you end up "
             "fighting, or something else happens. And then they try to blame it on "
             "you when you, like, came to them about the situation and they don't try "
             "to, like, de-escalate the problem. And then, when it leads to something "
             "bigger, now they wanna do something about it. But they could have did "
             "something when it was, like, a little issue.", "by": None, "feature": True}),
            ("p",
             "Many students described trying to warn adults about brewing conflicts "
             "or unsafe situations but reported feeling dismissed when concerns were "
             "raised proactively."),
            ("quote", {"text":
             "I'm not heard until it actually happens. And they don't do anything "
             "until it actually happens.", "by": None, "feature": True}),
            ("p",
             "Rather than relying primarily on reactive or punitive responses, youth "
             "noted the importance of prevention, early intervention, and trusted "
             "relationships with adults who understand young people's lives and "
             "communities. At the same time, many described complicated and sometimes "
             "contradictory feelings about police and other authority figures "
             "involved in conflict or crisis response."),
            ("quote", {"text":
             "They [police] should be preventionary but they're more reaction-based "
             "and it's a lot more, like, biased reactions…in like specific parts of "
             "the community.", "by": None, "feature": False}),
            ("p",
             "While many students acknowledged that law enforcement may play an "
             "important role in serious safety situations, particularly when weapons "
             "or immediate danger are present, they also expressed concerns that some "
             "responses can feel intimidating, escalate conflict, or produce "
             "additional harm. Youth further described how fear of arrest, "
             "deportation, racial bias, or escalation can shape whether young people "
             "and families feel safe seeking help from law enforcement, even during "
             "emergencies."),
            ("quote", {"text":
             "Some of my family members are undocumented, so if they have a problem, "
             "they can't call the police because they're just gonna get in trouble.",
             "by": None, "feature": False}),
            ("quote", {"text":
             "And they [police] just don't respond well. They're very much on edge, "
             "hand near [their] taser or near their weapon, and it's not, it doesn't "
             "make me feel safe, even around them.", "by": None, "feature": False}),
            ("p",
             "Several young people remarked on the value of clearer role alignment "
             "and more appropriate responses to different kinds of crises, "
             "distinguishing situations that require emergency intervention from "
             "those better addressed through communication, support, or de-escalation "
             "techniques."),
            ("quote", {"text":
             "I think depending on the situation, they [police] feel helpful and "
             "sometimes they feel like they're against you.", "by": None, "feature": True}),
            ("p",
             "Students also emphasized that trust and effective crisis response "
             "depend on consistent relationship-building and clearer communication "
             "between youth and authority figures. They explained that SROs and other "
             "adults should “make connections with the kids that they're there to "
             "protect” through ongoing engagement rather than only showing up during "
             "moments of punishment or crisis. Without these connections, police "
             "presence can feel unsettling rather than reassuring. One student shared "
             "that some young people avoid calling 911 because “they don't know "
             "what's gonna happen. They think that they're gonna end up in jail or "
             "they're gonna get in trouble with their family.”"),
            ("p",
             "Youth further noted the importance of transparency and mutual "
             "understanding around the roles and responsibilities of police, school "
             "staff, and other adults involved in safety and crisis response. "
             "Collectively, their narratives underscored a desire for crisis response "
             "systems that are preventive, relationship-centered, and appropriately "
             "matched to the nature of the situation, with greater emphasis on trust, "
             "communication, de-escalation, and community safety rather than "
             "responses perceived as unnecessarily punitive or reactionary."),
            ("photo", "photo-young-man"),
        ],
    },
    {   # ---- Theme 3 ----
        "num": 3, "accent": "terracotta",
        "title": "Not everyone has that perfect life",
        "subtitle": "Young people want to be seen and treated as whole, multi-layered individuals",
        "blocks": [
            ("p",
             "Young people express a strong desire to be seen as whole people and to "
             "be known as unique individuals rather than reduced to grades, behavior, "
             "or stereotypes. Many youth described feeling that adults in schools too "
             "often define students primarily through academic performance, rather "
             "than recognizing how such narrow perceptions can obscure the complexity "
             "of young people's lives, experiences, strengths, and challenges."),
            ("quote", {"text":
             "Not a lot of people feel like the teachers actually care about them and "
             "support them when it comes to anything but grades.", "by": None, "feature": False}),
            ("quote", {"text":
             "Most students have jobs, they have sports, they have family issues. And, "
             "like, teachers and counselors maybe, they don't really take that into "
             "account, and they only see you just failing your class and stuff when "
             "you're struggling…Also, like, not everybody has that perfect family "
             "life at home. Their parents might not be together. Um, their parents "
             "might be going through a lot of financial problems. Not everybody has "
             "that perfect life and just some people's escape is school, and then "
             "they have to go home and deal with all of that. And then they also have "
             "to deal with their grades and teachers continuously being like, at them "
             "for having bad grades, having bad attendance. Not all people have rides "
             "to school, have that support they need outside of school or even in "
             "school.", "by": None, "feature": True}),
            ("p",
             "Students emphasized that this dynamic affects young people across the "
             "academic spectrum: students struggling academically often felt judged, "
             "overlooked, or dismissed, while students with strong grades often felt "
             "adults assumed they were “fine” despite also experiencing stress, "
             "instability, family responsibilities, or emotional hardship. Youth "
             "expressed wanting teachers and school counselors to take a more holistic "
             "approach that recognizes how mental health, employment, caregiving "
             "responsibilities, and challenges outside of school shape students' "
             "lives, wellbeing, and academic experiences."),
            ("p",
             "Some young people described feeling that adults frequently dismissed or "
             "minimized their opinions because of their age, contributing to feelings "
             "of frustration, invisibility, and disconnection from adults and "
             "institutions. They expressed wanting relationships with adults "
             "characterized by listening, respect, and genuine interest in their "
             "experiences and perspectives."),
            ("quote", {"text":
             "No one takes what we say into consideration until we're yelling at them "
             "or throwing a tantrum…Then you're suspended. No one listens until you "
             "have those reactions…And then that automatically makes you in the wrong "
             "for having a valid reaction. For having a valid reason and opinion "
             "because you have opinions that need to be heard.", "by": None, "feature": True}),
            ("p",
             "The desire to be recognized as whole, multidimensional people also "
             "extended to how young people believed others in their communities "
             "should be understood and treated, emphasizing that individuals cannot "
             "simply be reduced to being “good” or “bad.”"),
            ("p",
             "Youth highlighted that people involved in violence or other harmful "
             "behaviors still exist within networks of family, friendship, care, and "
             "community connection. For instance, when discussing a local street "
             "crew, one young person explained that they “know, like, some of "
             "them…and my cousin's involved with them…now, they're always at my "
             "house. Everybody call my mom, ‘mom.’”"),
            ("p",
             "Young people also highlighted the value of school and community "
             "responses that recognize people's humanity and center empathy and "
             "social care."),
            ("quote", {"text":
             "Um, homelessness is a problem, but I don't think that like, it's "
             "necessarily, I don't want like homeless people not around. I want, like, "
             "us to help them more. Like, I think we should offer them more resources "
             "instead of just being like, ‘Oh, you can't be over here. Like, you need "
             "to move.’ I think it's important that we do more like community outreach "
             "and like really give back and give them the resources they need.",
             "by": None, "feature": False}),
            ("quote", {"text":
             "To add on that, I would say, like, if you try to demoralize the person "
             "who is about to commit a violent act on themselves or someone else, it's "
             "really bad to demoralize them and call 'em a bad person…Because that's "
             "just gonna drive them to actually commit it.", "by": None, "feature": False}),
            ("photo", "photo-sunset"),
        ],
    },
    {   # ---- Theme 4 ----
        "num": 4, "accent": "teal",
        "title": "People have these stereotypes",
        "subtitle": "Youth recognize racism as both a driver of violence and a form of violence",
        "blocks": [
            ("p",
             "Young people view racism, particularly anti-Black racism, as both a "
             "type of violence in itself and a force contributing to broader patterns "
             "of violence that shape their safety, wellbeing, and sense of belonging. "
             "They described experiencing and/or witnessing both explicit and subtle "
             "forms of racism in their everyday lives, including bullying, "
             "stereotyping, exclusion, and differential treatment in school settings. "
             "These experiences were seen as emotionally harmful and isolating, "
             "contributing to stress, insecurity and detachment."),
            ("quote", {"text":
             "I guess, for some people, like depending on your race and stuff, people "
             "have these stereotypes on [different] races, which tends to make people "
             "isolated because people don't want to hang out with them because they "
             "think they're going to do this or do something that that stereotype "
             "says or whatever. Like, for example, being Asian or Chinese, people "
             "would think that, ‘Oh you eat like dogs, like cats’ automatically when "
             "they first see you or ‘You're from China’ or something. So, I just feel "
             "like they shouldn't do that, and that's part of the reason why people "
             "tend to feel like they can't talk to anyone outside of their race.",
             "by": None, "feature": True}),
            ("p",
             "Young people also expressed frustration that schools and adults did not "
             "always respond effectively to incidents of racism, at times minimizing "
             "their experiences or failing to provide meaningful accountability, "
             "protection, and support."),
            ("quote", {"text":
             "I would say my brother, though, at school, I think he struggles a lot "
             "with like bullying and stuff…Like I think people make a lot of like "
             "racial comments to him and I think he struggles with it 'cause nobody "
             "really like punishes the other kids.", "by": None, "feature": False}),
            ("p",
             "Youth further connected these experiences as reflections of broader "
             "systems and historical patterns of racism that contribute to violence "
             "and unequal access to opportunities and support. They described racism "
             "as embedded not only in personal interactions, but also in schools, "
             "policing, and other systems of authority intended to provide safety and "
             "protection. These dynamics shape how safe, supported, and connected "
             "young people feel within their schools and communities."),
            ("quote", {"text":
             "Well, specifically because we're Black, so you know, instantly, we're "
             "like a target out of nowhere. Like you looked the wrong way, you moved "
             "the wrong way, you say the wrong thing, and it comes off as aggression "
             "to them [police].", "by": None, "feature": True}),
            ("p",
             "These reflections reinforce young people's broader calls for proactive, "
             "trauma-informed, and relationship-centered approaches that address both "
             "individual experiences of harm and the broader structural conditions "
             "contributing to violence, exclusion, and inequity."),
            ("photo", "photo-little-library"),
        ],
    },
    {   # ---- Theme 5 ----
        "num": 5, "accent": "purple",
        "title": "You need to be open to new ideas",
        "subtitle": "Youth value open-mindedness, opportunities for self-expression, and inclusive environments",
        "blocks": [
            ("p",
             "Young people emphasize the importance of open-mindedness – both within "
             "themselves and in others – as they explore their interests, identities, "
             "and sense of purpose. To achieve their goals, they expressed needing "
             "time, space, and supportive relationships that foster curiosity and "
             "opportunities for growth across multiple domains."),
            ("quote", {"text":
             "You need to be open to new ideas where, like there's new things in life "
             "to explore. 'Cause some people, they don't know what they wanna be or "
             "they don't know what they wanna do in the future and so if there's, "
             "like, new ideas open to you, you can kind of just discover what you "
             "wanna be and what you wanna do in the future. And that helps you be more "
             "successful 'cause you're passionate about it.", "by": None, "feature": True}),
            ("p",
             "Youth described feeling safest and most comfortable in environments "
             "where they can express who they are without fear of judgment, usually "
             "around family or friends."),
            ("quote", {"text":
             "Personally, for me, I feel more comfortable with like friends and family "
             "because I could feel like I could be myself around them and they know "
             "more about me than just a random stranger would.", "by": None, "feature": False}),
            ("quote", {"text":
             "No one judges me [at my house]. When I go outside, people [ask] "
             "questions like, ‘What's your race? Where you from?’", "by": None, "feature": False}),
            ("p",
             "They explained how real or perceived judgment from peers, teachers, or "
             "others, and feeling misunderstood or excluded because of appearance, "
             "race, gender identity, family background, or culture, can lead to "
             "isolation, low self-esteem, and social anxiety."),
            ("p",
             "One student described how quickly judging others, instead of being "
             "open-minded, can contribute to loneliness:"),
            ("quote", {"text":
             "Either, like, people judge too much and they just don't give you a "
             "chance to, like, get to know you or, um, we just, like, judge people too "
             "much.", "by": None, "feature": False}),
            ("p",
             "Youth also recognized how “us vs. them” thinking creates division and "
             "advocated for more opportunities and spaces where people from different "
             "backgrounds and identities can connect and feel included."),
            ("quote", {"text":
             "Have more clubs that aren't like specific- Well, I'm not saying don't "
             "have clubs that aren't specific to like races or things like that or "
             "culture, but also have those, if so, have those clubs be more open to "
             "people who are curious about that culture. Because there's a lot of "
             "culture clubs at my school, but the majority of the time, you have to "
             "either be of descent or like visually look a certain way. So it's very, "
             "like, you're side-eyed or like judged if you're not of that descent or "
             "like, ‘Why are you, what are you doing here?’ Things like that.",
             "by": None, "feature": True}),
            ("p",
             "Young people believe inclusion and connection can be built through "
             "kindness, respect, and “saying less rude stuff” among both youth and "
             "adults. Yet they also acknowledge the importance of fostering "
             "self-confidence and resilience to rise above the negativity, supported "
             "by trusted people to talk to and spaces to be oneself."),
            ("photo", "photo-graffiti"),
        ],
    },
    {   # ---- Theme 6 ----
        "num": 6, "accent": "terracotta",
        "title": "I think you have to balance it out",
        "subtitle": "Youth seek balance between online connection and offline spaces that support their growth",
        "blocks": [
            ("p",
             "Youth describe online activities like social media and gaming as "
             "important sources of connection and an appealing escape from everyday "
             "stressors, while also emphasizing that these spaces can foster "
             "comparisons, insecurity, and unhealthy distraction when not balanced "
             "with authentic offline experiences."),
            ("quote", {"text":
             "I think, it [gaming] has a lot of positive and negative effects. "
             "Positive being that, like, you can use gaming as a way to, like, "
             "disconnect with reality and just, like, have fun. But at the same time, "
             "when you get too deep into it, that disconnection from reality is gonna "
             "hit you later because you're gonna be too, like, you need to, like, do "
             "stuff, you know, outside. You can't be, like, on your phone all day and, "
             "like, playing games and stuff. You know what I mean?", "by": None, "feature": True}),
            ("p",
             "While online platforms allow young people to engage around shared "
             "interests and expand the diversity of peer networks that might not "
             "otherwise be accessible in real life, students described how they can "
             "also fall short in supporting deeper connection and exploration of "
             "interests and future pathways. Gaming and social media are seen as "
             "enjoyable and even restorative in moderation, yet potentially “very "
             "addictive” and isolating when they replace real-world engagement."),
            ("quote", {"text":
             "Well, for me, like whenever I feel sad about something, about me or "
             "something, I usually go on social media, maybe to get inspiration to "
             "make me like boost my confidence, but it doesn't make me feel any "
             "better. It just makes me worse because it just makes me feel like, ‘Oh, "
             "yeah. I want to be this, but, uh, I just can't,’ and it makes me worse. "
             "So I tend to feel more lonely. Yeah.", "by": None, "feature": False}),
            ("quote", {"text":
             "I definitely feel like it [social media] can make it [loneliness or "
             "connection] better sometimes because you could definitely meet people, "
             "meet different types of people and, I don't know, expand the type of "
             "people you hang out with and, I don't know, you could learn from them. "
             "In some ways, I think it makes it a little worse too.", "by": None, "feature": False}),
            ("quote", {"text":
             "I think you have to, like, balance it out. Like, between reality and "
             "then, like, games.", "by": None, "feature": True}),
            ("p",
             "In contrast, youth highlighted the importance of meaningful in-person "
             "connections and opportunities—such as sports, clubs, volunteering, "
             "internships, and job programs—that provide places “for students to go "
             "instead of just like going home and staying alone and having to resort "
             "to online.”"),
            ("p",
             "These opportunities allow young people to explore their interests, form "
             "identities rooted in passion rather than comparison, and build skills, "
             "gain career exposure, and access pathways to financial stability. They "
             "are seen as especially critical for youth with multiple marginalized "
             "identities and those facing structural barriers or limited access to "
             "resources, offering tangible pathways to upward mobility."),
            ("quote", {"text":
             "I think there should be more like programs where people can volunteer "
             "and stuff. Like going throughout, like, all the way up to high school "
             "and all that. I feel like I've struggled to find like if I wanna do like "
             "hospital volunteering or something, it's really hard to do that kind of "
             "stuff. And I think things like that, if they were easier and if you "
             "start at a younger age, people could like find out things that they "
             "like, maybe people make connections that are like valuable for later in "
             "life…Or like internship or like shadowing, things like that.",
             "by": None, "feature": False}),
            ("quote", {"text":
             "I think that actually, a lot of problems could be solved just by like "
             "giving students opportunities because I feel like they're less likely to "
             "engage in like not so good activities if they're given more "
             "opportunities early on and they have something that they want to work "
             "towards so they can set those goals and stuff. So just like early on, "
             "giving them like opportunities to explore different things, find out "
             "what they're passionate about.", "by": None, "feature": False}),
            ("p",
             "Youth also emphasized that these opportunities need to be more visible "
             "and consistently communicated through schools and community channels so "
             "that all young people are aware of and able to access them."),
            ("photo", "event-peace-signs"),
        ],
    },
]

# --------------------------------------------------------------------------- #
# Methodology (pp. 20–21) + demographic charts
# --------------------------------------------------------------------------- #
METHODOLOGY = {
    "heading": "Methodology",
    "participants_heading": "Participants and data collection",
    "participants": [
        ("p",
         "More than 100 middle and high school students from at least 14 schools in "
         "the Sacramento region attended the Student Voices event on February 12, "
         "2025. Among the 98 students who completed a brief demographic survey, the "
         "average age was 15 years, 68% identified as female, and participants "
         "represented diverse racial, ethnic, and cultural backgrounds. During lunch, "
         "individuals sat in small groups of between 6-12 young people and 1-3 adults "
         "who were designated as discussion group facilitators, scribes, and/or "
         "influential listeners. In each small group, the facilitator asked a series "
         "of questions using a semi-structured discussion guide (see the Discussion "
         "Guide section), developed by a team of researchers at the UC Davis Centers "
         "for Violence Prevention. The group's scribe took written notes of students' "
         "responses. At 12 tables, the discussions were also audio recorded. Students "
         "were asked to use only their first names and informed that their identities "
         "would be kept anonymous. Participation was voluntary, and students could "
         "excuse themselves from the discussion at any time. The discussions lasted "
         "approximately one hour, after which students were invited to share their "
         "thoughts about the discussion with the entire group. This full group share "
         "out activity was also audio recorded."),
    ],
    "analysis_heading": "Analysis",
    "analysis": [
        ("p",
         "Audio recordings were transcribed verbatim using a professional "
         "transcription service and reviewed for accuracy by UC Davis researchers. A "
         "team of four researchers conducted a rapid qualitative analysis, which "
         "involved summarizing each transcript (including illustrative quotes) using a "
         "standardized template in Microsoft Word and transferring the summaries into "
         "a matrix in Microsoft Excel to identify patterns within and across "
         "discussion groups. The research team met regularly throughout the process "
         "to establish consistency in the breadth and depth of information captured in "
         "the summaries and to discuss emerging patterns and their meanings. Through "
         "this process, the researchers identified six major, cross-cutting themes "
         "(or “key takeaways”) considered the most relevant, important, and distinct "
         "findings. These themes were then shared with a group of five youth "
         "researchers, who provided critical feedback during multiple in-person "
         "meetings on the themes' clarity, accuracy, relevance, context, and "
         "language. Their feedback was incorporated into subsequent revisions, as "
         "reflected in the final report. Quotes appearing in the final report were "
         "lightly edited for readability while preserving their underlying meaning."),
    ],
    "survey_n": 98,
    "survey_caption": "Demographic characteristics of students who completed the survey (n=98)",
}

# Demographic chart data (transcribed exactly from p. 20).
# "single" = mutually exclusive shares (sum ~100%); "multi" = select-all (sum >100%).
CHARTS = {
    "gender": {
        "title": "Gender",
        "kind": "donut", "select": "single",
        "data": [("Female", 68), ("Male", 31), ("Unknown", 1)],
        "note": None,
    },
    "grade": {
        "title": "Grade level",
        "kind": "donut", "select": "single",
        "data": [("8th", 32), ("9th", 22), ("12th", 17), ("11th", 16),
                 ("10th", 12), ("7th", 1)],
        "note": None,
    },
    "race": {
        "title": "Race and ethnicity",
        "kind": "bar", "select": "multi",
        "data": [("Hispanic or Latino/a/x", 32), ("White", 29),
                 ("Another race or ethnicity*", 25), ("Afghan", 24),
                 ("Black or African American", 20)],
        "note": ("*Includes Alaska Native or American Indian, Arab, Asian, Hmong, "
                 "Indian, and Pacific Islander or Native Hawaiian."),
    },
    "languages": {
        "title": "Languages spoken at home",
        "kind": "bar", "select": "multi",
        "data": [("English", 86), ("Spanish", 19), ("Persian (Farsi, Dari)", 17),
                 ("Another language*", 12)],
        "note": ("*Includes French, German, Hindi, Japanese, Pashto, Punjabi, "
                 "Samoan, and Turkish."),
    },
}

# --------------------------------------------------------------------------- #
# Discussion Guide (p. 22)
# --------------------------------------------------------------------------- #
DISCUSSION_GUIDE = {
    "heading": "Discussion Guide",
    "questions": [
        "To start, I'd like to ask everyone at the table to introduce themselves "
        "with four things: your first name, what school you're from, what grade "
        "you're in, and if you could only eat one snack for the rest of your life, "
        "what would it be?",
        "What do you think are the biggest safety concerns in your community?",
        "How does violence affect you or the lives of other young people in your "
        "community?",
        "What role do you think the police should play in addressing violence and "
        "safety concerns?",
        "Are there other people (besides police) that you think should be involved "
        "in keeping communities safe? Who and why?",
        "What could schools do more of or do differently to handle conflicts or "
        "safety concerns?",
        "Have you or someone you know ever had to call 911? What was that experience "
        "like?",
        "Are there any reasons why you or people in your community might be hesitant "
        "to call 911?",
        "What is one thing that you think would help you or your community feel "
        "safer?",
        "Where do you feel the most comfortable being your authentic self, and why?",
        "When young people feel lonely or isolated, what do you think are some "
        "reasons behind it?",
        "What kinds of activities or spaces help you build friendships and "
        "connections with others?",
        "How does social media affect feelings of loneliness or connection? Does it "
        "help or make it worse?",
        ("What about playing video games? What are some good and bad things about "
         "gaming?",
         ["How often do you play video games? What types of games do you enjoy the "
          "most? Do you mostly play alone, with friends (together in person or "
          "separately), or with people you meet online?"]),
        ("What could adults, schools, or communities do to help young people feel "
         "more connected or included?",
         ["Is there anything they could do more of, or differently?"]),
        "What's one goal you have for your future, and what kinds of support or "
        "resources would help you reach that goal?",
        "What is one thing you want the influential listeners to take away from "
        "these discussions today?",
        "What questions or topics should we explore at the next Student Voices "
        "event?",
    ],
}

# --------------------------------------------------------------------------- #
# Authorship & Acknowledgements (p. 23)
# --------------------------------------------------------------------------- #
ACKNOWLEDGEMENTS = {
    "heading": "Authorship & Acknowledgements",
    "principal_authors_heading": "Principal Authors",
    "principal_authors_org": "UC Davis Centers for Violence Prevention",
    "principal_authors": [
        "Amanda J. Aubel, MPH, Research Data Analyst",
        "Julia Lund, MPH, Research Data Analyst",
        "Nicole Kravitz-Wirtz, PhD, MPH, Associate Professor",
    ],
    "contributors_heading": "Contributors",
    "contributors": [
        {"org": "UC Davis Centers for Violence Prevention",
         "people": [
             "Alexandra Dent, MPH, Research Data Analyst",
             "Elizabeth Tomsich, PhD, Research Data Analyst",
             "Angela Bayer, PhD, Director of Engagement and Impact",
         ]},
        {"org": "Impact Sac",
         "people": [
             "Paris Dye, Director",
             "Terry Schneider, President",
             "Zheriah Marshall",
             "Kelly Bender",
             "Courtney Martin",
             "Angelina Solis",
         ]},
    ],
    "acknowledgements_heading": "Acknowledgements",
    "acknowledgements": (
        "The authors gratefully acknowledge the young people who generously shared "
        "their expert perspectives and life experiences with us to help increase "
        "understanding and spark action to make our communities safer and healthier."
    ),
    "thanks": [
        "Thank you to our youth researchers!",
        "Thank you to all influential listeners.",
    ],
    "citation_heading": "Suggested Citation",
    "citation": META["suggested_citation"],
}

# --------------------------------------------------------------------------- #
# Youth Researcher Biographies (p. 24)
# --------------------------------------------------------------------------- #
BIOS = {
    "heading": "Youth Researcher Biographies",
    "people": [
        {"name": "Jayden", "photo": "bio-jayden",
         "text":
         "Hi, my name is Jayden, and I am a student who is passionate about "
         "creativity, storytelling, and giving students a voice. Being part of this "
         "project gave me the opportunity to share my thoughts while contributing to "
         "conversations that can help improve understanding between students, "
         "schools, and communities. What makes me unique is my ability to express "
         "emotions and ideas through both creativity and communication. Whether "
         "through photography, writing, or discussion, I enjoy creating work that "
         "connects with others on a deeper level."},
        {"name": "Amelia", "photo": "bio-amelia",
         "text":
         "Hello, my name is Amelia Vandenberge, I am a Design and Communications "
         "studies double major at California State University, Sacramento. I have "
         "been a part of the Impact Sac family as a youth and volunteer for the past "
         "two years and have developed a strong connection to its drug and violence "
         "prevention, and mental health promotion initiatives. My long-term goal is "
         "to help communities design spaces that foster support, wellbeing, and "
         "positive growth for the people who use them."},
        {"name": "Samaria", "photo": "bio-samaria",
         "text":
         "Hello, my name is Samaria Marshall. I am 17 years old. I am a detailed "
         "person who loves details. I love to be of help to others and I'm also "
         "naturally super observant. I am such an intuitive person and I believe it's "
         "a superpower. I feel as though I am super adaptable even when things are "
         "hard for me. I love growth and striving to be better until it is no longer "
         "possible. Last but not least, I believe that the world forever spins, "
         "everything evolves, so why do you hold back in this one life time you have? "
         "Live life and love how you are living it."},
        {"name": "Deon'vay", "photo": "bio-deonvay",
         "text":
         "Hello everyone, my name is Deon'vay Brown. I am an influencer with Impact "
         "Sac and I was working on this project to help share the voice of our youth, "
         "and give adults a perspective from the youth they are affecting."},
        {"name": "Da'Von", "photo": "bio-davon",
         "text":
         "My name is Da'Von James, and I'm 19 years old with a passion for "
         "basketball, gaming, and creating content. As a high school graduate and "
         "soon to be father, I'm focused on building a successful future for myself "
         "and my family. I aspire to become a great dad, a loving husband, and a "
         "successful content creator through my gaming videos. Most importantly, I'm "
         "dedicated to growing my relationship with God while working toward my goals "
         "and creating a better life."},
    ],
}

# --------------------------------------------------------------------------- #
# Photo manifest — central alt-text + caption + credit registry.
#   alt:        concise DESCRIPTION of what is literally pictured (for screen
#               readers). Empty string "" => decorative (alt="" / aria-hidden).
#   caption:    visible caption shown to everyone (the youth researcher's own
#               reflection, verbatim) — present only on photovoice photos.
#   credit:     "Photo and caption by youth researcher X" line, verbatim style.
#   redundant:  False where alt adds info beyond the caption/surrounding text;
#               documented in EDITORIAL_NOTE / ACCESSIBILITY.md.
# --------------------------------------------------------------------------- #
PHOTOS = {
    # ---- Photovoice photographs (interpretive captions -> descriptive alt is additive) ----
    "photo-pinboards": {
        "file": "photo-pinboards.jpg",
        "alt": "A community bulletin board densely layered with overlapping flyers "
               "for student programs, clubs, and events, including a Sacramento Book "
               "Festival poster and a “Become a Sac State Orientation Leader” flyer.",
        "caption": "Campus pin boards offering and constantly rotating options of "
                   "activities and outreach programs that can help youth discover "
                   "their identity and get help from sources outside of parents or "
                   "police.",
        "credit": "Photo and caption by youth researcher Amelia",
    },
    "photo-young-man": {
        "file": "photo-young-man.jpg",
        "alt": "A close-up, low-angle, motion-blurred photo of a teenage boy with "
               "glasses, his head tilted back and mouth open mid-shout, against a "
               "pale daytime sky.",
        "caption": "I notice a young man who wants to be heard. The image reveals one "
                   "messed up system in our society...that we, the youth, are "
                   "choosing to step in and fight for what we believe is right.",
        "credit": "Photo and caption by youth researcher Jayden",
    },
    "photo-sunset": {
        "file": "photo-sunset.jpg",
        "alt": "A golden sunset low on the horizon over a calm lake, framed by the "
               "dark silhouettes of bare branches and trees in the foreground.",
        "caption": "I see the light of the sun almost being consumed by the "
                   "darkness...It reminds me of people I see every day. Slowly being "
                   "consumed by darkness, until that one light, that glimmer of hope "
                   "shows up.",
        "credit": "Photo and caption by youth researcher Jayden",
    },
    "photo-little-library": {
        "file": "photo-little-library.jpg",
        "alt": "A small “Little Free Library” book box on a wooden post beside a "
               "suburban sidewalk, with an agave plant and gravel bed in front and a "
               "tree-lined residential street behind.",
        "caption": "[This photo is] showcasing the opportunities and possibilities to "
                   "connect with youth on a personal level through hobbies and likes "
                   "such as books/reading and community sharing. BUT you don't see "
                   "these ‘little free libraries’ in many ‘less wealthy’ "
                   "neighborhoods.",
        "credit": "Photo and caption by youth researcher Amelia",
    },
    "photo-graffiti": {
        "file": "photo-graffiti.jpg",
        "alt": "A row of graffiti-covered dumpsters in an alley in front of a "
               "warehouse wall painted with bright, colorful street-art murals under "
               "a clear blue sky.",
        "caption": "I see a space that's normally disregarded and is considered "
                   "‘gross’ or ‘irrelevant.’ It shows us that sometimes things may "
                   "seem wrong or unusual at first but through trust, beautiful things "
                   "can be born. Sometimes people don't see the potential in things "
                   "and push down communities, cultures, and groups because they "
                   "don't understand...Open-mindedness can lead to the beautification "
                   "of the strangest places – not everything that is ‘wrong’ is bad.",
        "credit": "Photo and caption by youth researcher Amelia",
    },
    # ---- Atmospheric event candids (brief functional alt; no caption in source) ----
    "event-group-table": {
        "file": "event-group-table.jpg",
        "alt": "Four young people stand together beside a table in a school "
               "auditorium at the Student Voices event, with rows of seats and a "
               "crowd behind them.",
        "caption": None, "credit": None,
    },
    "event-peace-signs": {
        "file": "event-peace-signs.jpg",
        "alt": "Three young women smile and make peace signs and hand-hearts toward "
               "the camera while seated in the event audience.",
        "caption": None, "credit": None,
    },
    "event-discussion-1": {
        "file": "event-discussion-1.jpg",
        "alt": "Students lean over a table writing notes with colored pens during a "
               "small-group discussion.",
        "caption": None, "credit": None,
    },
    "event-stage": {
        "file": "event-stage.jpg",
        "alt": "A sound technician at a mixing board watches a speaker on stage "
               "address the seated audience under stage lighting.",
        "caption": None, "credit": None,
    },
    "event-discussion-2": {
        "file": "event-discussion-2.jpg",
        "alt": "Students and an adult facilitator talk around a table covered with "
               "notes, pens, and papers during a discussion group.",
        "caption": None, "credit": None,
    },
    "event-group-photo": {
        "file": "event-group-photo.jpg",
        "alt": "A large group of about one hundred Student Voices participants "
               "gathered together on stage beneath screens reading “Impact Sac "
               "Student Voices.”",
        "caption": None, "credit": None,
    },
    # ---- Bio portraits (minimal identifying alt; name is adjacent) ----
    "bio-jayden": {"file": "bio-jayden.jpg",
                   "alt": "Portrait of Jayden Talbot holding a Youth Action Research "
                          "Fellowship certificate.", "caption": None, "credit": None},
    "bio-amelia": {"file": "bio-amelia.jpg",
                   "alt": "Portrait of Amelia Vandenberge.", "caption": None, "credit": None},
    "bio-samaria": {"file": "bio-samaria.jpg",
                    "alt": "Portrait of Samaria Marshall.", "caption": None, "credit": None},
    "bio-deonvay": {"file": "bio-deonvay.jpg",
                    "alt": "Portrait of Deon'vay Brown.", "caption": None, "credit": None},
    "bio-davon": {"file": "bio-davon.jpg",
                  "alt": "Portrait of Da'Von James.", "caption": None, "credit": None},
}

# --------------------------------------------------------------------------- #
# Table of contents (logical sections of this edition; anchors set by builders)
# --------------------------------------------------------------------------- #
TOC = [
    # Matches the original report's contents page, which begins at Background
    # (the "What is Student Voices?" intro precedes the contents page, as in the
    # original, so it is intentionally not listed here).
    ("background", "Background"),
    ("takeaways", "Key Takeaways"),
    ("themes", "Theme Summaries"),
    ("methodology", "Methodology"),
    ("discussion-guide", "Discussion Guide"),
    ("acknowledgements", "Authorship & Acknowledgements"),
    ("bios", "Youth Researcher Biographies"),
]

# --------------------------------------------------------------------------- #
# Editorial note (disclosed in HTML/MD/PDF + docs/ACCESSIBILITY.md)
# --------------------------------------------------------------------------- #
EDITORIAL_NOTE = {
    "heading": "About this accessible edition",
    "paras": [
        "This is a faithful, accessible re-creation of the *Impact Sac Student "
        "Voices 2025 Report* (originally designed in Canva by Bulletpoints for the "
        "UC Davis Centers for Violence Prevention and Impact Sac). It was rebuilt as "
        "structured HTML, a tagged PDF/UA-1, and Markdown so the report works with "
        "screen readers, keyboard navigation, text resizing, and assistive "
        "technology while preserving the energy of the original magazine layout.",
        "All participant quotes and report text are reproduced **verbatim**, "
        "including informal phrasing and the source's own spelling; nothing was "
        "paraphrased and no numbers were invented or recomputed. The original PDF is "
        "published alongside these editions for reference.",
        "The four demographic charts on the Methodology page were rebuilt as "
        "decorative graphics paired with real data tables, so the underlying numbers "
        "are available to everyone, including screen-reader users. Multi-select "
        "questions (race/ethnicity and languages) sum to more than 100%, as in the "
        "original.",
        "**Image descriptions.** Each photovoice photograph carries the youth "
        "researcher's own caption (their interpretation) **and** a short alt-text "
        "description of what is literally pictured. Because the captions are "
        "reflective rather than descriptive, the alt text adds information a "
        "screen-reader user would otherwise miss — it is complementary, not "
        "redundant. Bio portraits use brief identifying alt text; purely decorative "
        "shapes are hidden from assistive technology. Photo metadata (including any "
        "location data) was stripped before publication.",
    ],
}
