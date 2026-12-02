# Spec for blog/outsourced-sdr-vs-appointment-setting-vs-lead-generation.html. Build: python3 tools/blogkit.py tools/posts/outsourced-sdr-vs-appointment-setting-vs-lead-generation.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


SAASTR = 'https://www.saastr.com/only-7-of-you-have-really-gotten-outsourced-sdrs-to-work'
GARTNER = 'https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-sales-survey-finds-61-percent-of-b2b-buyers-prefer-a-rep-free-buying-experience'
GOOGLE = 'https://support.google.com/a/answer/14229414'
FTC = 'https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business'
TSR = 'https://www.ftc.gov/business-guidance/resources/complying-telemarketing-sales-rule'
HUSCH = 'https://www.huschblackwell.com/newsandinsights/ftc-amends-telemarketing-sales-rule-to-increase-recordkeeping-requirements-and-cover-business-to-business-telemarketing-calls'
COGNISM = 'https://www.cognism.com/cold-calling-report-2025'
MARTAL = 'https://martal.ca/telemarketing-appointment-setting-lb'
BRIDGE25 = 'https://www.bridgegroupinc.com/research/2025-sdr-models-metrics-report-the-bridge-group'

fig1 = figure(1, table(['', 'Lead generation agency', 'Appointment setting company', 'Outsourced SDR team'], [
    ['<b>What you receive</b>', 'Contacts or leads that match your profile', 'Meetings booked on your calendar', 'A rep or team running the SDR function for you'],
    ['<b>Who talks to the buyer first</b>', 'You do', 'The provider, then you', 'The provider, in your name, over months'],
    ['<b>Unit of success</b>', 'Leads delivered', 'Meetings held', 'Pipeline and what the market tells you'],
    ['<b>What you must define</b>', 'The lead criteria', 'The qualified meeting', 'The ICP, the meeting and the messaging'],
    ['<b>Who you need in house</b>', 'Someone to work every lead fast', 'A closer with open calendar time', 'A closer, plus someone to review the work'],
    ['<b>Main risk</b>', 'Leads nobody follows up', 'Meetings that are not real opportunities', 'A black box sending in your name'],
]), 'The three models side by side. The names overlap in marketing copy, so compare what each provider actually hands you and who owns the first conversation.')

fig2 = figure(2, bar_chart('Cold call conversations that end in a booked meeting', [
    ('Industry standard (approx.)', 2),
    ('Cognism study, 2024', 4.82),
    ('Specialist team, 2025', 6.7),
], unit='%', vmax=10, highlight=('Specialist team, 2025',)),
    f'Share of cold call conversations that turned into a booked meeting, as reported in the {a(COGNISM, "Cognism State of Cold Calling 2025")} (team data from WHAM). Even strong teams book a meeting from a small share of conversations, which is why a meeting is a much scarcer output than a lead.')

fig3 = figure(3, steps('How to choose between the three models', [
    ('ICP', 'who and why now'),
    ('Meeting', 'write the definition'),
    ('Capacity', 'who follows up'),
    ('Model', 'leads, meetings, SDR'),
    ('Pilot', 'one segment'),
], accent=('Capacity',)),
    'A simple order of decisions. The step most buyers skip is capacity (amber): who on your side will work the leads or take the meetings the provider delivers.')

POST = {
    'slug': 'outsourced-sdr-vs-appointment-setting-vs-lead-generation',
    'title': 'Outsourced SDR vs appointment setting vs lead generation agency: what you actually get',
    'h1': 'Outsourced SDR vs appointment setting vs lead generation agency: what you <em>actually</em> get',
    'description': 'The difference between a lead generation agency, an appointment setting company and an outsourced SDR team: what each delivers, who owns the first conversation, the risks and how to choose.',
    'category': 'Outbound',
    'date': '2026-12-02',
    'date_label': 'December 2, 2026',
    'hero_img': 'cover-outsourced-sdr-vs-appointment-setting-vs-lead-generation',
    'card_img': 'cover-outsourced-sdr-vs-appointment-setting-vs-lead-generation',
    'card_title': 'Outsourced SDR vs appointment setting vs lead generation agency',
    'card_text': 'Leads, meetings or a whole SDR function: what each model delivers and how to pick one.',
    'takeaways': [
        'A lead generation agency hands you contacts, an appointment setting company hands you meetings, and an outsourced SDR team runs the whole top-of-funnel function in your name.',
        'The right model depends less on the provider and more on your side: who will work the leads, who will take the meetings and who will review what is sent.',
        'Whatever you buy, write down what counts as a qualified lead or meeting before launch. Most disputes with providers are definition disputes.',
        'Your brand and your legal exposure travel with every email and call, so ask how each provider handles sender rules, opt outs and the FTC telemarketing rules.',
    ],
    'intro': (
        '<p>Search for outbound help and three labels come up again and again: lead generation agency, appointment setting company and outsourced SDR. Providers use them loosely, often on the same page, so it is easy to compare three proposals that sound alike and are actually selling different things.</p>'
        '<p>This guide separates them. For each model we explain what you receive, who talks to the buyer first, what you need on your side to make it work and where it usually goes wrong. Then we give you a short way to choose, and the questions to ask whichever provider you shortlist. We run an outbound service ourselves, so at the end we say where our model sits and when it is not the right fit.</p>'
    ),
    'cta': {
        'inline_lead': 'Not sure which model you need?',
        'inline_text': 'Book a 30 minute call. We will look at your market and your team and tell you honestly whether you need leads, meetings or a full outbound function.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Outbound you can <em>see</em>, approved by a person.',
        'band_text': 'Scout finds the accounts, Lens researches them and Quill drafts the email. Your dedicated Agent Base manager approves every message before it reaches a buyer, and you watch it all on a live dashboard.',
    },
    'sections': [
        ('short-answer', 'The short answer: three different outputs', (
            '<p>The difference is what you receive. A lead generation agency delivers contacts or leads that match your profile, an appointment setting company delivers meetings booked on your calendar, and an outsourced SDR team runs the whole sales development function for you, from research to booked meeting, over months.</p>'
            '<p>That sounds simple, but the labels blur in practice. Some lead generation agencies also send emails. Some appointment setters call themselves outsourced SDRs. Some outsourced SDR firms are paid per meeting, which makes them appointment setters in everything but name. So do not compare providers by the label on their website. Compare them by three things:</p>'
            '<ul><li><b>The output.</b> Is it a list, a meeting or a running program with replies, learning and pipeline?</li>'
            '<li><b>The first conversation.</b> Who speaks to the buyer first, in whose name, and can you see what was said?</li>'
            '<li><b>Your side of the work.</b> What do you need in house for the output to turn into revenue?</li></ul>'
            + fig1 +
            '<p>Read the table from the bottom up. The main risk of each model points to the work you must do on your side. Leads fail when nobody calls them. Meetings fail when nobody agreed what a real opportunity looks like. An outsourced SDR program fails when you cannot see what it sends in your name.</p>'
        )),
        ('lead-generation', 'What a lead generation agency delivers', (
            '<p>A lead generation agency delivers people and companies that match your ideal customer profile, usually with contact details and sometimes with a signal of interest. It does not usually own the conversation that turns a lead into a meeting; your team does.</p>'
            '<p>In B2B, "lead" can mean very different things, so ask which kind you are buying:</p>'
            '<ul><li><b>Researched contacts.</b> Accounts and decision makers that fit your filters, verified and enriched. Useful if you already have people who prospect well and simply lack time to build lists.</li>'
            '<li><b>Engaged leads.</b> People who downloaded content, attended an event or answered a campaign. Warmer, but the intent is often light.</li>'
            '<li><b>Hand raisers.</b> People who replied that they want to talk. These are close to a meeting, and the line between a lead agency and an appointment setter starts to disappear here.</li></ul>'
            '<p><b>When it works.</b> A lead generation agency fits teams that already have SDRs or a founder who prospects, and whose bottleneck is the research, not the outreach. It also fits when you want to keep the first conversation fully in house, for example because your product needs a technical first call.</p>'
            '<p><b>Where it goes wrong.</b> The most common failure is not bad data. It is leads sitting in a CRM for days. Leads lose value quickly, and a list nobody works is an expense with no output. Before buying leads, decide who will follow up on each one, how fast and how many touches they will make.</p>'
            '<p>Also ask how the data is sourced and refreshed, what happens with bounced or wrong contacts and whether the list belongs to you if you stop. Contacts change jobs often, so a list bought once loses accuracy over time.</p>'
        )),
        ('appointment-setting', 'What an appointment setting company delivers', (
            '<p>An appointment setting company delivers meetings: a qualified prospect on your calendar, ready to talk to your closer. It owns the outreach and the first conversation, by phone, email or LinkedIn, and hands over once the meeting is booked.</p>'
            '<p>A meeting is a much scarcer output than a lead. In the ' + a(COGNISM, 'Cognism State of Cold Calling 2025') + ', the report puts the industry standard at around 2% of cold call conversations ending in a booked meeting, against 4.82% in its own 2024 study and 6.7% for the specialist team whose data it analyzed. Many conversations, and many more dials, sit behind every meeting.</p>'
            + fig2 +
            '<p><b>When it works.</b> Appointment setting fits companies with a proven offer, a clear buyer and closers who have open calendar time but no time to prospect. It is also a fast way to test whether a new segment will take meetings at all.</p>'
            '<p><b>Where it goes wrong.</b> Almost always in the definition of a qualified meeting. If the definition is loose, meetings with the wrong title, the wrong company size or no real problem still count. A ' + a(MARTAL, 'buyer scorecard from one appointment setting provider') + ' recommends judging vendors on show rate, sales acceptance and opportunity impact rather than on meetings booked, and we agree: a booked meeting is the start of the measure, not the end.</p>'
            '<p>Agree in writing on the role, company fit, the problem the person must have and what must be confirmed before booking. Agree what happens when a meeting no-shows or turns out not to be a fit. And ask to see the messages and call notes behind each meeting, because the conversation that booked it shapes what the buyer expects when they show up.</p>'
        )),
        ('outsourced-sdr', 'What an outsourced SDR team delivers', (
            '<p>An outsourced SDR team delivers the sales development function itself: one or more reps, plus management, who research accounts, run outreach, handle replies and book meetings for you over an ongoing period. You get meetings, but also the learning that comes with running outbound every day.</p>'
            '<p>That learning is the real difference from appointment setting. An SDR program produces replies, objections and patterns by segment: which problems buyers recognize, which titles answer, which messages fall flat. If you can see that information, it shapes your positioning and your product. If you cannot, you are buying meetings with extra steps. We cover the model in more depth in ' + '<a href="/blog/sdr-as-a-service">what SDR as a Service means</a>' + ' and compare it with hiring in ' + '<a href="/blog/outsourced-sdr-vs-in-house-sdr">outsourced SDR vs in-house SDR</a>' + '.</p>'
            '<p><b>When it works.</b> An outsourced SDR team fits companies that want a steady outbound motion but are not ready to hire, train and manage SDRs themselves. Ramp is a real cost of the in-house route: the Bridge Group\'s ' + a(BRIDGE25, '2025 SDR Metrics Report') + ' puts average in-house SDR ramp at about three months.</p>'
            '<p><b>Where it goes wrong.</b> The track record is mixed. In a ' + a(SAASTR, 'SaaStr poll of more than 1,200 people') + ', only 7% said outsourced SDRs had really worked for them, and another 26% said they had sort of worked. The reasons repeat across buyer forums: reps spread across too many clients, messaging the client never approved and no access to replies.</p>'
            '<p>The fix is visibility and approval. Ask to approve the first sequence before launch, to read every email and every reply, and to know who works your account and on how many others. Our ' + '<a href="/blog/questions-to-ask-outsourced-sdr-agency">12 questions to ask an outsourced SDR agency</a>' + ' cover this in detail.</p>'
        )),
        ('risks', 'What stays your responsibility in all three', (
            '<p>In all three models, your brand and much of your legal exposure stay with you. The provider sends or calls in your name, to the exact people you want as customers, so a careless program can hurt you with the buyers you most want to win.</p>'
            '<p><b>Buyer attention.</b> A ' + a(GARTNER, 'Gartner survey of 632 B2B buyers') + ' found that 73% actively avoid suppliers who send irrelevant outreach. Volume without relevance does not just fail to book meetings; it can close doors for later.</p>'
            '<p><b>Email rules.</b> Google\'s ' + a(GOOGLE, 'email sender guidelines') + ' ask senders to authenticate their mail and keep the user-reported spam rate below 0.1%, never reaching 0.3%. The FTC\'s ' + a(FTC, 'CAN-SPAM compliance guide') + ' says the law makes no exception for business-to-business email and that you cannot contract away your legal responsibility; the company promoted and the company sending can both be held liable.</p>'
            '<p><b>Phone rules.</b> Most business-to-business calls are exempt from much of the FTC\'s ' + a(TSR, 'Telemarketing Sales Rule') + ', but not all of it. Since the 2024 amendments, as ' + a(HUSCH, 'Husch Blackwell summarizes') + ', B2B telemarketing calls must comply with the rule\'s prohibitions on material misrepresentations and false or misleading statements. A provider who overpromises on the phone to get a meeting is a risk to you, not only to them.</p>'
            '<p>So whichever model you choose, ask the same practical questions: whose domains and inboxes send the email, who monitors spam rates and bounces, how opt outs are honored, what callers are allowed to say and who reviews it. This is not legal advice; when in doubt, ask your own counsel.</p>'
        )),
        ('how-to-choose', 'How to choose the right model for your stage', (
            '<p>Choose by your capacity, not by the provider\'s pitch. If you have people who prospect well but lack research time, buy leads. If you have closers with open calendars and a proven offer, buy meetings. If you have neither the time nor the team to run outbound, buy the function, with full visibility.</p>'
            + fig3 +
            '<p>Work through the decisions in order:</p>'
            '<ol><li><b>Write your ICP and your reason to reach out now.</b> Which companies, which titles, and what event or signal makes this the right month to contact them.</li>'
            '<li><b>Write the qualified meeting definition.</b> Even if you only buy leads, this tells the provider what a good lead turns into.</li>'
            '<li><b>Check your capacity.</b> Who follows up on leads within a day? Who takes the meetings? Who reviews messaging and replies each week?</li>'
            '<li><b>Pick the model that fills the gap.</b> Leads for a research gap, meetings for a prospecting gap, an outsourced SDR team for a function gap.</li>'
            '<li><b>Pilot one segment.</b> Judge the pilot on meeting quality and what you learned about the market, not on activity counts.</li></ol>'
            '<p>A few signals that you are buying the wrong model: you buy leads and they sit untouched; you buy meetings and your closers keep saying they were not real; you buy an SDR program and you cannot say, after two months, which message works best for which segment. Each of these means the gap is somewhere other than where you placed the spend.</p>'
            '<p>If you are earlier than all of this and still deciding whether your first sales hire should prospect or close, start with ' + '<a href="/blog/hire-sdr-or-ae-first">should a founder hire an SDR or an AE first</a>' + '.</p>'
        )),
        ('agent-base', 'Where the Agent Base fits', (
            '<p>The Agent Base is closest to an outsourced SDR team, with one difference: AI agents do the research, drafting, sending and reply sorting, and a dedicated Agent Base manager reads and approves every email before it reaches a buyer. You get the function and the learning, with the work visible on a live dashboard.</p>'
            '<ul><li><b>Scout</b> finds accounts that match your profile and show a reason to buy now, and <b>Lens</b> researches each one before anything is written.</li>'
            '<li><b>Quill</b> drafts emails in your voice. Your dedicated Agent Base manager edits or approves every draft, so nothing goes out on autopilot.</li>'
            '<li><b>Relay</b> sends approved emails at a safe pace, <b>Echo</b> sorts replies and drafts answers, and <b>Atlas</b> writes a brief for each booked meeting.</li>'
            '<li>You approve the target profile, the meeting definition and the first messages before launch, and you can read every send and every reply.</li></ul>'
            '<p>Where it is not the right fit: if you only need a list because your own team already prospects well, a lead source is simpler. If your sale depends on live phone calls from day one, a team of human callers will serve you better, and our ' + '<a href="/talent">talent team</a>' + ' can help you hire bilingual SDRs and cold callers from Latin America. For a closer look at how AI and human SDRs compare, read ' + '<a href="/blog/ai-sdr-vs-human-sdr">AI SDR vs human SDR</a>' + '.</p>'
        )),
    ],
    'conclusion': (
        '<p>Lead generation agencies, appointment setting companies and outsourced SDR teams can all work, but they sell different outputs and ask different things of you. The label matters less than what you receive and who owns the first conversation.</p>'
        '<ol><li><b>Leads</b> fit teams that already prospect well and lack research time. Decide who follows up before you buy.</li>'
        '<li><b>Meetings</b> fit teams with closers and a proven offer. Write the qualified meeting definition first.</li>'
        '<li><b>An outsourced SDR team</b> fits teams without the time or people to run outbound. Insist on approval and full visibility.</li>'
        '<li><b>Your brand and your legal exposure</b> stay with you in every model, so ask how email and phone rules are handled.</li>'
        '<li><b>Pilot one segment</b> and judge it on quality and learning, not activity.</li></ol>'
        '<p>If you want a second opinion on which model fits your team, <a href="' + CAL + '"' + EXT + '>book a call</a> about the Agent Base. We will tell you if one of the other models is the better choice.</p>'
    ),
    'faq': [
        ('What is the difference between lead generation and appointment setting?',
         'Lead generation delivers contacts or leads that match your profile, and your team turns them into meetings. Appointment setting delivers meetings booked on your calendar, with the provider handling the outreach and first conversation.'),
        ('What does a lead generation agency do?',
         'It finds and qualifies people and companies that match your ideal customer profile, usually with verified contact details and sometimes with a signal of interest. Some also run campaigns, so ask exactly what you receive and who contacts the buyer first.'),
        ('Is an outsourced SDR the same as an appointment setter?',
         'Not quite. An appointment setter is judged on meetings booked. An outsourced SDR team runs the whole sales development function over months, including research, messaging, replies and the learning that comes from them, as well as booking meetings.'),
        ('Which is better for a startup: leads, meetings or an outsourced SDR?',
         'It depends on who you have. If the founder or a rep prospects well but lacks time, leads can be enough. If you have a closer with open calendar time, meetings fit. If nobody can run outbound, an outsourced SDR team with full visibility is the safer choice.'),
        ('What should count as a qualified appointment?',
         'Agree it in writing before launch: the role or title, company fit such as industry and size, the problem the person must have and what must be confirmed before booking. Also agree how no-shows and poor fits are handled.'),
        ('Am I responsible if an outbound provider breaks email or calling rules?',
         'Often yes. The FTC says you cannot contract away CAN-SPAM responsibility, and B2B calls must still avoid misrepresentations under the Telemarketing Sales Rule. Ask every provider how they handle these rules. This is not legal advice.'),
        ('Where does the Agent Base fit among these models?',
         'It is closest to an outsourced SDR team. AI agents research, draft, send and sort replies, and a dedicated Agent Base manager approves every email. You approve the profile and meeting definition and can see all the work on a live dashboard.'),
    ],
}
