# Spec for blog/cold-email-reply-rate-benchmarks.html. Build: python3 tools/blogkit.py tools/posts/cold-email-reply-rate-benchmarks.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


INSTANTLY = 'https://instantly.ai/cold-email-benchmark-report-2026'
SALESHANDY = 'https://www.saleshandy.com/blog/cold-email-statistics'
BELKINS = 'https://belkins.io/blog/cold-email-response-rates'
WOODPECKER = 'https://woodpecker.co/blog/cold-email-statistics/'
BACKLINKO = 'https://backlinko.com/email-outreach-study'
CLEVERLY = 'https://www.cleverly.co/blog/cold-email-benchmarks-by-industry'

fig1 = figure(1, bar_chart('Cold email reply rate benchmarks from Instantly\'s 2026 report: average and top performers', [
    ('Platform average', 3.43),
    ('Top 25% of senders', 5.5),
    ('Top 10% of senders', 10.7),
], unit='%', vmax=13, highlight=('Platform average',)),
    'The average cold email gets a reply a little over 3% of the time, and the best senders reach roughly three times that. Data from '
    + a(INSTANTLY, 'Instantly\'s Cold Email Benchmark Report 2026') + ', covering campaigns sent on its platform during 2025. The top tier values are thresholds: 5.5% and above, and 10.7% and above.')

fig2 = figure(2, table(['Metric', 'What it counts', 'Why it matters'], [
    ['<b>Reply rate</b>', 'Any reply, divided by emails delivered or by contacts reached (check which)', 'The common headline number. Includes "not interested," "wrong person" and sometimes auto-replies'],
    ['<b>Positive reply rate</b>', 'Replies that show interest, divided by the same base', 'Much closer to pipeline. Usually a fraction of the total reply rate'],
    ['<b>Reply rate per contact</b>', 'Contacts who replied at any step, divided by contacts in the sequence', 'Fairer for multi-step sequences, since one person can receive four or five emails'],
    ['<b>Reply rate per email sent</b>', 'Replies divided by every email sent, follow-ups included', 'Always lower than per contact. This is how some agencies report very low averages'],
    ['<b>Meetings held per contact</b>', 'Meetings that actually took place, divided by contacts reached', 'The number a sales leader cares about. Every other metric is a step toward it'],
]), 'Five ways to count "replies." Before comparing your results with any benchmark, check which base it uses. Belkins, for example, divides replies by '
    + a(BELKINS, 'total emails sent') + ', which is one reason its reported average is far lower than other vendors\' figures.')

fig3 = figure(3, bar_chart('Average cold email reply rate by campaign size (number of contacts in the campaign)', [
    ('Under 50 contacts', 5.8),
    ('200 to 500 contacts', 3.0),
    ('500 or more contacts', 2.1),
], unit='%', vmax=7.5, highlight=('Under 50 contacts',)),
    'Smaller, tighter campaigns get more replies per contact. Figures as reported by '
    + a(WOODPECKER, 'Woodpecker\'s 2026 cold email statistics') + '; the 200 to 500 value is shown there as an approximate figure. '
    + a(SALESHANDY, 'Saleshandy\'s 2026 analysis') + ' of more than 30 million emails shows the same direction, with reply rates falling as prospect lists grow.')

POST = {
    'slug': 'cold-email-reply-rate-benchmarks',
    'title': 'Cold email reply rate benchmarks (and what moves them)',
    'h1': 'Cold email reply rate benchmarks <em>(and what moves them)</em>',
    'description': 'The average cold email reply rate is around 3 to 5%, and top senders reach 10% or more. What the benchmarks really measure, and the levers that move your reply rate.',
    'category': 'Outbound',
    'date': '2026-12-01',
    'date_label': 'December 1, 2026',
    'hero_img': 'cover-cold-email-reply-rate-benchmarks',
    'card_img': 'cover-cold-email-reply-rate-benchmarks',
    'card_title': 'Cold email reply rate benchmarks (and what moves them)',
    'card_text': 'What an average and a good reply rate look like in 2026, why the benchmarks disagree, and the levers that actually move the number.',
    'takeaways': [
        'Recent large studies put the average cold email reply rate at about 3 to 5%, and the top tenth of senders at 10% or more.',
        'Benchmarks disagree mostly because they count differently: per email or per contact, all replies or only interested ones. Check the base before you compare.',
        'The biggest levers are targeting and list size, follow-ups, relevance and short, plain emails. Timing tweaks matter far less.',
        'Reply rate is a means, not the goal. Track positive replies and meetings held, because those are what turn into pipeline.',
    ],
    'intro': (
        '<p>"Is our reply rate good?" is one of the first questions anyone running cold email asks, and one of the hardest to answer honestly. Every tool and agency publishes its own benchmark, the numbers range from under 1% to over 15%, and most of them measure something slightly different.</p>'
        '<p>This guide pulls the recent benchmarks together and explains what they mean. It covers the average reply rate in 2026, why studies disagree, what a good rate looks like for different markets, and the levers that move the number most: list size and targeting, follow-ups, relevance and length. It ends with the metrics worth tracking once you are past the reply.</p>'
    ),
    'cta': {
        'inline_lead': 'Want more replies that turn into meetings?',
        'inline_text': 'Book a 30 minute call about the Agent Base. We will look at your market, your current outreach and where replies are getting lost.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Fewer emails. More <em>real</em> replies.',
        'band_text': 'Scout, Lens, Quill, Relay, Echo and Atlas find accounts with a reason to buy, research them, draft the emails, sort the replies and brief every meeting. Your dedicated Agent Base manager approves every email before it reaches a buyer, and you see each reply and meeting on a live dashboard.',
    },
    'sections': [
        ('average', 'What is the average cold email reply rate?', (
            '<p>The average B2B cold email reply rate in recent large studies is roughly 3 to 5%. Instantly\'s 2026 benchmark report puts the platform average at '
            + a(INSTANTLY, '3.43%') + ', and Saleshandy\'s analysis of more than 30 million emails found an average of ' + a(SALESHANDY, '4.5%') + '.</p>'
            '<p>The spread between average and excellent is wide. In Instantly\'s data, the top quarter of senders reach 5.5% or more, and the top tenth reach 10.7% or more:</p>'
            + fig1 +
            '<p>A few things to keep in mind when reading these figures:</p>'
            '<ul><li><b>They come from software platforms.</b> Instantly, Saleshandy and Woodpecker report what happens across their users\' campaigns, which mixes careful senders with people blasting large lists. The average is pulled down by the second group.</li>'
            '<li><b>They change year to year.</b> Woodpecker\'s 2026 roundup notes that the Instantly average ' + a(WOODPECKER, 'fell from 5.1% in 2024') + '. Inbox providers have tightened their filters, and buyers receive more automated outreach than ever.</li>'
            '<li><b>Some sources report much lower averages.</b> Belkins, an agency, reported an average of ' + a(BELKINS, '0.45%') + ' across its 2025 campaigns. That is not a contradiction so much as a different way of counting, which the next section explains.</li></ul>'
            '<p>The practical takeaway: a reply rate around 3% per contact is typical, 5% and above is good, and 10% or more puts you among the best senders. If you are well below 1% per contact, something more basic is likely wrong, such as deliverability or the list itself.</p>'
        )),
        ('why-they-disagree', 'Why reply rate benchmarks disagree', (
            '<p>Benchmarks disagree mainly because they use different bases: replies per email or per contact, all replies or only interested ones. Two teams with identical results can report very different reply rates depending on which base they choose.</p>'
            + fig2 +
            '<p>The most common sources of confusion:</p>'
            '<ul><li><b>Per email versus per contact.</b> If a contact gets four emails and replies once, that is one reply per contact but one reply per four emails. Dividing by every email sent, as ' + a(BELKINS, 'Belkins does') + ', produces much smaller numbers than dividing by contacts.</li>'
            '<li><b>All replies versus positive replies.</b> A "please remove me" counts as a reply in most tools. Saleshandy separates the two and puts the average positive reply rate at ' + a(SALESHANDY, '3 to 5%') + ' in its own tiers, while its total reply rate is higher.</li>'
            '<li><b>Auto-replies.</b> Out of office messages can inflate reply counts if the tool does not filter them. Always check whether your platform excludes them.</li>'
            '<li><b>Who is in the sample.</b> An agency running researched campaigns for clients and a software platform with thousands of self-serve users are measuring very different populations.</li></ul>'
            '<p>The fix is simple: decide on your own definition and stick with it. For most teams, the most useful pair is replies per contact (to compare with public benchmarks) and positive replies per contact (to judge whether outreach is working). Write the definition down, so that everyone, inside and outside the team, reports the same way.</p>'
        )),
        ('good-rate', 'What a good reply rate looks like for your market', (
            '<p>A good reply rate depends on who you are emailing. Smaller companies, founders and some industries reply more often, while large enterprises, senior executives at big firms and heavily targeted sectors reply less, so compare yourself with your own segment, not with an overall average.</p>'
            '<p>What the 2026 data shows by segment:</p>'
            '<ul><li><b>Company size.</b> In Belkins\' 2025 data, companies with up to 10 employees replied at ' + a(BELKINS, 'more than three times the rate') + ' of companies with over 10,000. Fewer gatekeepers and fewer competing vendors make a difference.</li>'
            '<li><b>Seniority.</b> The same study found founders and owners replied more often than C-level executives, who replied more often than vice presidents. At smaller companies, the person at the top is often also the person with the problem.</li>'
            '<li><b>Industry.</b> Cleverly\'s industry roundup shows ' + a(CLEVERLY, 'legal services at the top') + ' of the range and consulting in the upper half, with SaaS and software toward the bottom. Software buyers are among the most heavily emailed people in B2B, which pushes their reply rates down.</li></ul>'
            '<p>Use these patterns as a starting point, not a target. The most reliable benchmark is your own history: once you have a few hundred contacts through a sequence in one segment, that is the number to beat.</p>'
            '<p>One warning about chasing segments with high reply rates. A high reply rate from companies that are too small to buy, or from people who cannot start a buying process, is worse than a modest rate from the right accounts. The goal is not the most replies but the most replies from people you would want on your calendar.</p>'
        )),
        ('targeting', 'Targeting and list size move reply rates the most', (
            '<p>The single biggest lever on reply rate is who you email. Smaller, better researched lists consistently get more replies per contact than large ones, because each message is more likely to reach someone with a real reason to care.</p>'
            + fig3 +
            '<p>Saleshandy\'s data points the same way: in its 2026 analysis, ' + a(SALESHANDY, 'sequences with fewer prospects') + ' had much higher reply rates than larger ones, and reply rates fell as lists grew. Cleverly reports the same 5.8% average for campaigns of ' + a(CLEVERLY, '50 or fewer recipients') + ', against 2.1% for larger lists.</p>'
            '<p>Why small lists win:</p>'
            '<ul><li><b>Better fit.</b> When you only choose a few dozen accounts, you choose the ones that match your best customers.</li>'
            '<li><b>Better timing.</b> Small lists can be built around signals, such as a new leader, a funding round or a job post, that make the email timely.</li>'
            '<li><b>Better writing.</b> It is possible to write something specific to each account when there are 40 of them. It is not possible with 4,000.</li>'
            '<li><b>Better deliverability.</b> Fewer emails per inbox per day, fewer bounces and fewer spam complaints keep your domain healthy, so more emails reach the inbox in the first place.</li></ul>'
            '<p>This is why the same tool can produce a 2% reply rate for one sender and a 10% rate for another. The software is the same; the list is not. Our guide to <a href="/blog/lead-generation-saas-companies">outbound for SaaS companies</a> walks through building a list around buying signals.</p>'
        )),
        ('follow-ups', 'Follow-ups: where nearly half of replies come from', (
            '<p>Follow-ups matter a great deal: across large datasets, a big share of replies arrive after the first email. In Instantly\'s 2026 report, ' + a(INSTANTLY, '58% of replies came from the first step') + ' and the other 42% came from steps two to four.</p>'
            '<p>Other studies agree on the direction:</p>'
            '<ul><li>Woodpecker reports an average reply rate of ' + a(WOODPECKER, '8.3% for sequences with several follow-up steps') + ', against 4.1% for campaigns with no follow-ups, and notes that many reps never send a follow-up at all.</li>'
            '<li>Backlinko\'s older study of 12 million outreach emails found that one extra follow-up ' + a(BACKLINKO, 'raised replies by 65.8%') + '. It looked at outreach for links and partnerships rather than sales, but the pattern carries over.</li>'
            '<li>Saleshandy\'s data shows that each additional step brings fewer new replies than the one before, with the first follow-up doing most of the work.</li></ul>'
            '<p>How to write follow-ups that earn replies:</p>'
            '<ul><li><b>Add something new each time.</b> A second reason, a short insight, a relevant example or a different angle on the problem. "Just checking in" adds nothing.</li>'
            '<li><b>Keep them shorter than the first email.</b> Two or three sentences is plenty.</li>'
            '<li><b>Stop at a sensible point.</b> Three or four total touches is a common range. Past that, each step adds few replies and more risk of annoying a future buyer.</li>'
            '<li><b>Respect every "no".</b> Stop the sequence the moment someone replies, positive or negative.</li></ul>'
        )),
        ('relevance-length', 'Relevance, length and timing', (
            '<p>After targeting and follow-ups, the next biggest levers are relevance and length: emails that show you know the reader\'s situation, written in a few short lines, get more replies. Timing of the send matters, but much less than most teams assume.</p>'
            '<p><b>Relevance.</b> Woodpecker reports that campaigns with advanced personalization average about ' + a(WOODPECKER, '18% reply rates, around double') + ' those without it. Real personalization is not a first name and a company name in the first line. It is a reason for writing that only applies to this account, such as a recent hire, an expansion or a change in their market, tied to a problem you solve.</p>'
            '<p><b>Length.</b> Short emails do better. Instantly found that its best senders keep first-touch emails ' + a(INSTANTLY, 'under 80 words') + '. A good first email fits in three parts: why you are writing now, what you think they might be dealing with, and a light question.</p>'
            '<p><b>The ask.</b> Saleshandy found that soft calls to action, such as asking whether something is a priority, produced ' + a(SALESHANDY, '78% more positive replies') + ' than hard asks for a meeting. Asking for a 30 minute call in the first line of a stranger\'s inbox is a lot; asking a simple question is not.</p>'
            '<p><b>Timing.</b> Most studies find midweek sends do slightly better, with Instantly pointing to ' + a(INSTANTLY, 'Tuesday and Wednesday') + ' and Belkins to morning sends. These effects are real but small. Fixing the list or the message almost always moves reply rates more than moving the send time.</p>'
            '<p><b>Deliverability.</b> None of this matters if the email lands in spam. Warmed up domains, verified addresses and modest daily volumes are the floor every other lever stands on.</p>'
        )),
        ('beyond-replies', 'Track what comes after the reply', (
            '<p>Reply rate is a useful health check, but it is not the goal; positive replies and meetings held are. A campaign with a lower reply rate can be the better campaign if more of its replies come from the right people and turn into real conversations.</p>'
            '<p>The metrics worth tracking every week:</p>'
            '<ol><li><b>Delivered rate.</b> If emails bounce or land in spam, nothing else can work.</li>'
            '<li><b>Reply rate per contact.</b> The health check, comparable with public benchmarks.</li>'
            '<li><b>Positive reply rate per contact.</b> Replies that show interest or ask for more.</li>'
            '<li><b>Meetings booked and meetings held.</b> Many booked meetings never happen, so count the ones that do.</li>'
            '<li><b>Meetings accepted by your closer.</b> The meeting was with the right person, at the right company, about a real need.</li></ol>'
            '<p>In the Agent Base, this is how outreach is run and reported. <b>Scout</b> and <b>Lens</b> find and research accounts with a reason to buy, so lists stay small and relevant. <b>Quill</b> drafts each email, your dedicated Agent Base manager approves every one, and <b>Relay</b> sends it. <b>Echo</b> reads and sorts every reply, so interested replies go straight to the Agent Base manager, and <b>Atlas</b> briefs each booked meeting. Every email, reply and meeting appears on a live dashboard as it happens, so you can see the whole path from send to meeting, not only the reply rate.</p>'
            '<p>If you are comparing outside partners, ask how they define a reply and a meeting before you compare their numbers. Our list of <a href="/blog/questions-to-ask-outsourced-sdr-agency">questions to ask an outsourced SDR agency</a> covers that and more.</p>'
        )),
    ],
    'conclusion': (
        '<p>Cold email reply rate benchmarks are useful, as long as you know what they measure. A typical reply rate in 2026 is around 3 to 5% per contact, good is above 5% and the best senders reach 10% or more. But two teams can report very different numbers for the same results, and a high reply rate from the wrong people is not a win.</p>'
        '<p>To recap:</p>'
        '<ol><li><b>Know the averages.</b> Roughly 3 to 5% per contact on average, 10% or more for the top tenth of senders.</li>'
        '<li><b>Check the base.</b> Per email or per contact, all replies or positive ones, with or without auto-replies.</li>'
        '<li><b>Compare with your segment.</b> Company size, seniority and industry all shift what good looks like.</li>'
        '<li><b>Fix the list first.</b> Smaller, researched, signal based lists move reply rates the most.</li>'
        '<li><b>Follow up with something new.</b> Nearly half of replies arrive after the first email.</li>'
        '<li><b>Write short and relevant.</b> Under 80 words, a real reason for writing and a soft ask.</li></ol>'
        '<p>If you want help turning more of your outreach into real conversations, <a href="' + CAL + '"' + EXT + '>book a call about the Agent Base</a>. We will look at your market, your current results and where replies are being lost.</p>'
    ),
    'faq': [
        ('What is a good cold email reply rate?',
         'Recent large studies put the average B2B cold email reply rate at about 3 to 5% per contact. Above 5% is good, and 10% or more puts you among the top tenth of senders.'),
        ('Why is my cold email reply rate below 1%?',
         'A rate that low usually points to a basic problem: emails landing in spam, a poorly matched list, or generic messages. Check deliverability first, then tighten the list and make the reason for writing specific to each account.'),
        ('What is the difference between reply rate and positive reply rate?',
         'Reply rate counts every response, including "not interested" and "wrong person." Positive reply rate counts only replies that show interest. Positive replies are a much better predictor of meetings and pipeline.'),
        ('How many follow-ups should a cold email sequence have?',
         'Three or four total touches is a common range. Large datasets show a big share of replies arrive after the first email, but each extra step brings fewer new replies, so stop before the sequence becomes noise.'),
        ('Does personalization really increase reply rates?',
         'Yes, when it is real. Woodpecker reports that campaigns with advanced personalization reach roughly double the reply rate of generic ones. Real personalization means a reason for writing that applies only to that account, not just a first name.'),
        ('What is the best day to send cold emails?',
         'Most studies find midweek, especially Tuesday and Wednesday mornings, does slightly better. The effect is small compared with improving the list or the message.'),
        ('Should I judge an outbound partner by reply rate?',
         'Not on its own. Ask how they count replies, then look at positive replies, meetings held and meetings your team accepted. Those numbers show whether outreach is producing pipeline.'),
    ],
}
