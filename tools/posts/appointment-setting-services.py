# Spec for blog/appointment-setting-services.html. Build: python3 tools/blogkit.py tools/posts/appointment-setting-services.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


CALENDLY = 'https://calendly.com/blog/reduce-no-show-rates-sales'
REVENUEHERO = 'https://www.revenuehero.io/blog/what-is-a-no-show-rate'
FTC_SPAM = 'https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business'
TSR = 'https://www.ftc.gov/business-guidance/resources/complying-telemarketing-sales-rule'
GOOGLE = 'https://support.google.com/a/answer/14229414'
FCC_AI = 'https://wsgr.com/en/insights/fcc-rules-ai-generated-voices-are-artificial-under-the-tcpa.html'
GARTNER_VALIDATE = 'https://www.gartner.com/en/newsroom/press-releases/2026-05-20-gartner-survey-finds-sixty-nine-percent-of-b-two-b-buyers-turn-to-sales-reps-to-validate-ai-generated-insights'

fig1 = figure(1, table(['What you get', 'What to check'], [
    ['<b>Target list</b>', 'Built from your written ICP, shared with you, and yours to keep.'],
    ['<b>Messaging</b>', 'Every script and email approved by you before launch; changes approved too.'],
    ['<b>Outreach</b>', 'Which channels, from which domains and numbers, in whose name, at what pace.'],
    ['<b>Booked meetings</b>', 'Each one meets the written definition of a qualified meeting.'],
    ['<b>Meeting brief</b>', 'Who the person is, why they agreed, what was promised, and what to ask.'],
    ['<b>Confirmation and reminders</b>', 'Calendar invite from a real person, a reminder before the call, and a clear path to reschedule.'],
    ['<b>Weekly report</b>', 'Outcomes (held meetings, qualified meetings, replies) next to activity, plus what buyers are saying.'],
]), 'The seven things an appointment setting service should deliver, and the question to ask about each. A provider that cannot show you each line in month one is selling activity, not appointments.')

fig2 = figure(2, timeline('The first 30 days of an appointment setting service', [
    (0, 7, 'Setup', 'ICP, definition, access'),
    (7, 14, 'Messages', 'Scripts and emails approved'),
    (14, 21, 'Launch', 'First touches, first replies'),
    (21, 30, 'First meetings', 'Held, scored, reviewed'),
], 30, unit='days', accent=('First meetings',)),
    'A realistic first month. Setup and message approval take time, and email infrastructure needs warming before volume grows. Judge month one on the quality of the first meetings and what buyers say, not on the count.')

fig3 = figure(3, bar_chart('What Calendly found about sales meeting no-shows', [
    ('Say no-shows are a top challenge', 36),
    ('Say automated reminders cut no-shows', 88),
    ('Average drop in no-show rate with reminders', 28),
], unit='%', vmax=100, highlight=('Average drop in no-show rate with reminders',)),
    f'Three findings from Calendly surveys of revenue teams and its own sales users. Vendor data without a published sample size, so read it as direction, not a benchmark. Source: {a(CALENDLY, "Calendly")}.')

POST = {
    'slug': 'appointment-setting-services',
    'title': 'Appointment setting services: what you get and what to check',
    'h1': 'Appointment setting services: what you get and what to <em>check</em>',
    'description': 'What a B2B appointment setting service should actually deliver, what the first 30 days look like, what should arrive with every booked meeting, which numbers to ask for each week and which contract terms to check.',
    'category': 'Outbound',
    'date': '2026-12-08',
    'date_label': 'December 8, 2026',
    'hero_img': 'cover-appointment-setting-services',
    'card_img': 'cover-appointment-setting-services',
    'card_title': 'Appointment setting services: what you get and what to check',
    'card_text': 'The seven deliverables, the meeting handoff, the weekly report and the contract terms that protect you.',
    'takeaways': [
        'An appointment setting service delivers qualified meetings on your sales team\'s calendar, plus the list, messages, briefs and reports behind them. If you only get a calendar invite, you are missing most of what you should be paying attention to.',
        'The first 30 days are mostly setup: a written definition of a qualified meeting, approved messages and warmed infrastructure. Judge month one on the quality of the first meetings, not the count.',
        'Every booked meeting should arrive with a short brief and a reminder plan. Calendly reports its sales users cut no-shows by 28% on average with automated reminders.',
        'Check the contract for what counts as a meeting, how no-shows are handled, who owns the data and domains, who is responsible for compliance, and how you can leave.',
    ],
    'intro': (
        "<p>An appointment setting service is an outside team that contacts your target buyers by phone, email or LinkedIn and books qualified sales meetings for your team. You handle the meeting; they handle everything that happens before it. That sounds simple, and the sales pages make it sound simpler, which is why so many buyers only find out what they actually bought a month after signing.</p>"
        "<p>This guide is about the part after the sales pitch: what an appointment setting service should deliver, what the first 30 days look like, what should arrive with every booked meeting, which numbers to ask for each week, and which contract terms to read twice. Each section opens with the direct answer.</p>"
    ),
    'cta': {
        'inline_lead': 'Want meetings that arrive with context?',
        'inline_text': 'Book a 30 minute call to see the Agent Base: AI agents research and draft, a dedicated Agent Base manager approves every email, and Atlas writes a brief for every booked meeting.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Meetings you can <em>see</em> being made.',
        'band_text': 'Scout finds accounts with a reason to talk, Lens researches them and Quill drafts the email. Your dedicated Agent Base manager approves every message, Relay sends it, Echo sorts every reply and Atlas briefs you before each meeting.',
    },
    'sections': [
        ('what-you-get', 'What an appointment setting service delivers', (
            "<p>An appointment setting service delivers qualified meetings with your target buyers, booked on your team's calendar, along with the target list, approved messages, meeting briefs and weekly reports that produced them. The meeting is the headline; the rest is what lets you check whether the meetings are real and whether the work is improving.</p>"
            "<p>Most providers describe their service in terms of activity: calls made, emails sent, sequences launched. Those numbers matter to the provider. What matters to you is a short list of outputs:</p>"
            + fig1 +
            "<p>Two items in that table deserve extra attention because they are the easiest to skip.</p>"
            "<p><b>The written definition of a qualified meeting.</b> Without it, every disagreement later becomes a debate about whether a meeting \"counts\". The definition should name the company profile, the roles that qualify, the problem or trigger that must be present, and what the buyer agreed to. Write it before launch and attach it to the contract.</p>"
            "<p><b>Ownership of the list and the messages.</b> The accounts researched and the messages that worked are the most valuable thing the service produces, after the meetings themselves. You should be able to see them during the engagement and keep them after it ends.</p>"
            "<p>A good provider will also tell you what the service is not. Appointment setting does not replace your sales process, fix an unclear ICP or close deals. It fills the top of the calendar. If the meetings it books do not turn into pipeline, the cause may be the definition, the targeting, the message or your own follow up, and a good provider helps you find out which.</p>"
        )),
        ('first-30-days', 'What the first 30 days should look like', (
            "<p>The first 30 days of an appointment setting service are mostly preparation: agreeing on the ICP and the meeting definition, approving messages, setting up access and sending infrastructure, then a cautious launch. Expect the first held meetings in the second half of the month, and judge them on quality, not volume.</p>"
            + fig2 +
            "<p><b>Week one: setup.</b> The provider should interview your sales team, review recent wins and losses, and write down the ICP and the qualified meeting definition. You give access to your calendar, CRM fields and any brand or legal rules. If outreach is by email, new sending domains are registered and authenticated in your company's name.</p>"
            "<p><b>Week two: messages.</b> Call scripts, email sequences and LinkedIn notes are drafted and sent to you for approval. Read them as if you were the buyer. If they could have been sent to any company in your market, ask for more specific versions.</p>"
            "<p><b>Week three: launch.</b> Outreach starts at a modest pace. Email volume grows slowly, because " + a(GOOGLE, "Google's sender guidelines") + " expect authenticated mail, easy unsubscribes and a low spam complaint rate, and new domains that send too much too soon get filtered. Calls usually start earlier because they need no warm up.</p>"
            "<p><b>Week four: first meetings.</b> The first meetings are held, scored against the definition and reviewed together. This is the most useful conversation of the month: what buyers said, which messages got replies, which accounts were wrong.</p>"
            "<p>A provider that promises a full calendar in week one is usually skipping setup, and setup is where the quality comes from. A provider that has nothing to show by day 30, not even replies and objections, is a different warning sign.</p>"
        )),
        ('handoff', 'What should arrive with every booked meeting', (
            "<p>Every booked meeting should arrive with a calendar invite from a real person, a short written brief, and a plan for confirmation and reminders. The brief tells your rep who they are meeting and why that person agreed; the reminders protect the meeting from becoming a no-show.</p>"
            "<p>A useful meeting brief fits on half a page:</p>"
            "<ul><li><b>Who:</b> name, title, company, and a line on what the company does.</li>"
            "<li><b>Why now:</b> the trigger or reason the account was contacted, such as a new leader, an expansion or a hiring wave.</li>"
            "<li><b>What was said:</b> the message or call that got the yes, and the buyer's own words if they replied.</li>"
            "<li><b>What was promised:</b> the agenda the buyer agreed to, so your rep does not run a different meeting.</li>"
            "<li><b>What to ask:</b> two or three questions that confirm or rule out fit quickly.</li></ul>"
            "<p>The brief matters because buyers arrive prepared. Gartner found that " + a(GARTNER_VALIDATE, '69% of B2B buyers turn to sales reps to validate AI-generated insights') + "; a rep who knows why the buyer took the meeting can do that job from the first minute.</p>"
            "<p><b>No-shows are the other half of the handoff.</b> RevenueHero, a scheduling vendor, defines the no-show rate as " + a(REVENUEHERO, 'the percentage of scheduled demos where the prospect does not attend') + " and puts typical demo no-show rates at 20 to 40 percent, without citing a source. Calendly's numbers point the same way:</p>"
            + fig3 +
            "<p>Calendly's practical advice is simple: for outbound meetings, " + a(CALENDLY, 'offer times only in the next five days') + ", send automated reminders 24 hours and 4 hours before the meeting, and share a short agenda after booking. Ask your provider who sends the confirmation and reminders, from whose address, and what happens when the buyer does not show: a reschedule attempt, a follow up, or nothing.</p>"
        )),
        ('weekly-report', 'The weekly numbers to ask for', (
            "<p>Ask for a weekly report that puts outcomes first: meetings held, meetings that met the qualified definition, positive replies and what buyers said. Activity numbers such as calls and emails belong in the report too, but only as context for the outcomes.</p>"
            "<p>A report you can actually use has three parts:</p>"
            "<ol><li><b>Outcomes.</b> Meetings booked, meetings held, no-shows, meetings that met the definition, and meetings your team rejected with the reason. Held and qualified matter more than booked.</li>"
            "<li><b>Signals from the market.</b> Positive and negative replies by segment and title, the most common objections in buyers' own words, and accounts that asked to be contacted later. This is often the most valuable part of the whole service.</li>"
            "<li><b>Health and activity.</b> Accounts contacted, calls, emails, bounce and spam complaint rates, and any domain or number problems. These explain the outcomes and protect your brand.</li></ol>"
            "<p>Watch the trend, not one week. Early weeks are noisy. Over a month, you should see the share of held meetings that meet the definition stay high or rise, objections get more specific, and the target list get sharper as weak segments are dropped.</p>"
            "<p>Be wary of a report that only shows activity, or only shows booked meetings without what happened next. Ask your sales team to mark every meeting as qualified or not within a day, using the written definition, and share that back with the provider. The service can only improve against feedback it receives.</p>"
            "<p>Finally, ask for a monthly review in addition to the weekly report: one call where the provider explains what they changed, why, and what they will try next. A provider that cannot explain its own changes is probably not making any.</p>"
        )),
        ('contract', 'Contract terms to read twice', (
            "<p>Read the contract for five things: what counts as a meeting, how no-shows and rejected meetings are handled, who owns the data, domains and recordings, who is responsible for compliance, and how either side can end the agreement. Most disputes with appointment setting providers come from one of those five being vague.</p>"
            "<ul><li><b>Meeting definition.</b> Attach the written qualified meeting definition. State who decides whether a meeting qualifies and how quickly.</li>"
            "<li><b>No-shows and rejections.</b> What happens when a buyer does not attend, reschedules twice or turns out not to fit? Whatever the commercial model, the contract should say whether such meetings count toward what was promised.</li>"
            "<li><b>Ownership.</b> Target lists, contact data, notes, call recordings, email sequences, sending domains and CRM records should belong to you, or at least be exported to you when the engagement ends.</li>"
            "<li><b>Compliance.</b> The provider contacts buyers in your company's name, so its mistakes are your problem. The FTC's " + a(FTC_SPAM, 'CAN-SPAM compliance guide') + " makes clear that both the company whose product is promoted and the company that sends the message may be held responsible. For calls, the FTC's " + a(TSR, 'Telemarketing Sales Rule guide') + " explains the US rules on telemarketing, including recordkeeping. Ask the provider to state which rules it follows, how it handles opt outs and do-not-contact requests, and how it records consent where required. This is not legal advice; check with counsel for your markets.</li>"
            "<li><b>Exit.</b> Notice period, a handover of everything listed under ownership, and what happens to meetings already booked.</li></ul>"
            "<p>Also check two quieter clauses. First, exclusivity: can the provider run the same campaign for your direct competitors at the same time? Second, AI and automation: if the provider uses AI to write emails or AI voices to call, the contract should say so, and it should say who reviews what is sent. Under the TCPA, " + a(FCC_AI, "the FCC treats AI-generated voices as artificial") + ", which brings stricter consent rules for certain calls.</p>"
        )),
        ('red-flags', 'Red flags in the first month', (
            "<p>The clearest red flags in the first month are messages you never approved, meetings you cannot trace back to a conversation, reports that show only activity, and a provider that resists a written meeting definition. Any one of them is worth a direct conversation; two or more usually mean the engagement will not improve on its own.</p>"
            "<ul><li><b>Unapproved messaging.</b> Buyers mention an email or a call you have never seen. Every script and template should have your sign off.</li>"
            "<li><b>Meetings without a story.</b> You cannot see what was said to get the yes. If the brief is empty, ask for the email thread or call notes.</li>"
            "<li><b>Wrong people.</b> Meetings with job seekers, vendors, students or people far outside the agreed titles. One is a mistake; a pattern is a targeting or incentive problem.</li>"
            "<li><b>Pressure to count.</b> Arguments about whether a clearly unqualified meeting counts. A good provider wants rejected meetings flagged, because that is how targeting improves.</li>"
            "<li><b>Silence on deliverability.</b> No word about bounces, spam complaints or domain health. Problems here damage your brand long after the contract ends.</li>"
            "<li><b>No market learning.</b> After a month of outreach, the provider cannot tell you what buyers are saying or which segment responds best.</li></ul>"
            "<p>The positive signs mirror these. The provider asks you hard questions about your ICP in week one, sends you messages to approve without being asked, flags its own bad meetings, and brings you buyer objections you had not heard before. Those habits predict better results than any promise in the proposal.</p>"
        )),
        ('agent-base', 'How the Agent Base handles each of these', (
            "<p>The Agent Base is BL Agency's outbound service for US B2B companies: AI agents do the research and drafting, and a dedicated Agent Base manager approves every email before it reaches a buyer. It is built around the checks in this guide, so you can see the work behind every meeting.</p>"
            "<ul><li><b>Target list:</b> Scout finds companies that show a reason to buy right now and the person who decides, and you can see the accounts.</li>"
            "<li><b>Messaging:</b> Lens researches each account and Quill drafts the email, so the first touch carries something specific to that company.</li>"
            "<li><b>Approval:</b> your dedicated Agent Base manager reads and approves every message. Nothing reaches a buyer without this step.</li>"
            "<li><b>Sending and replies:</b> Relay sends approved emails at a safe pace and keeps the follow up schedule; Echo reads and sorts every reply and passes interested buyers to the manager.</li>"
            "<li><b>Meeting brief:</b> Atlas spots each booked meeting and writes a short brief covering who they are, why we wrote and what to ask.</li></ul>"
            "<p>The Agent Base is not a pay-per-appointment call center, and it is not the right fit for every company. If your ICP is still unclear, we will say so and spend the first weeks learning which segment responds. If you want to see it running for your own market, book a call.</p>"
        )),
    ],
    'conclusion': (
        "<p>An appointment setting service is only as good as what you can check. The meetings matter most, but the list, the messages, the briefs and the reports are how you know the meetings are real and getting better. To recap:</p>"
        "<ol><li><b>Know the seven deliverables</b>: target list, messaging, outreach, qualified meetings, briefs, reminders and a weekly report.</li>"
        "<li><b>Expect a real setup month</b>, with a written meeting definition and approved messages before any volume.</li>"
        "<li><b>Demand a brief with every meeting</b> and a clear plan for confirmations, reminders and no-shows.</li>"
        "<li><b>Read the weekly report for outcomes and market learning</b>, not activity.</li>"
        "<li><b>Check the contract</b> for the meeting definition, no-show handling, ownership, compliance and exit.</li>"
        "<li><b>Act early on red flags</b>: unapproved messages, meetings without a story and reports without learning.</li></ol>"
        "<p>If you want meetings that arrive with the research and the reason behind them, " + a(CAL, 'book a call about the Agent Base') + " and see how AI agents and a dedicated Agent Base manager work together.</p>"
    ),
    'faq': [
        ('What is an appointment setting service?',
         'An appointment setting service is an outside team that contacts your target buyers by phone, email or LinkedIn and books qualified sales meetings for your team. Your team runs the meetings; the service handles the research, outreach, follow up and scheduling before them.'),
        ('What should an appointment setting service include?',
         'At minimum: a target list built from your ICP, messages you approve, outreach on agreed channels, meetings that meet a written qualified definition, a brief for each meeting, confirmations and reminders, and a weekly report on outcomes and buyer feedback.'),
        ('How long before an appointment setting service books meetings?',
         'Expect the first weeks to go to setup: the ICP, the meeting definition, message approval and email infrastructure. First held meetings usually come in the second half of the first month. Judge month one on meeting quality and buyer feedback, and later months on qualified meetings and pipeline.'),
        ('What is a normal no-show rate for booked sales meetings?',
         'Vendor estimates commonly put demo no-show rates at 20 to 40 percent, but they rarely publish their data. Short booking windows, a clear agenda and automated reminders 24 hours and 4 hours before the meeting are the most common ways to bring the rate down.'),
        ('Who owns the data from an appointment setting campaign?',
         'Whatever the contract says, so make it say you do. Target lists, contact data, notes, call recordings, sequences, sending domains and CRM records should belong to you or be exported to you when the engagement ends.'),
        ('Am I responsible if an appointment setter breaks email or calling rules?',
         'You can be. The FTC states that both the company promoted in a commercial email and the company that sends it may be held responsible under CAN-SPAM. Ask the provider which rules it follows and how it handles opt outs, and check with counsel for your markets.'),
        ('Is the Agent Base an appointment setting service?',
         'It books meetings, but it works differently from a classic appointment setting call center. AI agents research accounts and draft emails, a dedicated Agent Base manager approves every message, and Atlas writes a brief for every booked meeting, so you can see the work behind each one.'),
    ],
}
