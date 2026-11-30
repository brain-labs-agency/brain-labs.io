# Spec for blog/what-is-a-qualified-meeting.html. Build: python3 tools/blogkit.py tools/posts/what-is-a-qualified-meeting.py
EXT = ' target="_blank" rel="noopener"'
CAL = 'https://cal.com/vero-grados-bl-agency/bl-meetings'


def a(href, text):
    return f'<a href="{href}"{EXT}>{text}</a>'


SCALE = 'https://www.scalevp.com/resources/sdr-qualified-lead-definition-handoff'
GITLAB = 'https://handbook.gitlab.com/handbook/marketing/sales-development/roe-kpis-faq/'
FOCUS = 'https://focus-digital.co/average-no-show-rate-for-booked-sales-meetings-by-booking-channel/'
CLEVERLY = 'https://www.cleverly.co/blog/qualified-sales-meeting'

fig1 = figure(1, steps('From booked meeting to real pipeline', [
    ('Booked', 'invite accepted'),
    ('Held', 'the buyer showed up'),
    ('Accepted', 'your closer says it fits'),
    ('Opportunity', 'a deal in the pipeline'),
], accent=('Accepted',)),
    'Four numbers that often get reported as one. A qualified meeting is not just a booked one: it has to be held and then accepted by whoever runs the sales call. GitLab\'s sales handbook, for example, gives the account executive '
    + a(GITLAB, '48 hours after the meeting') + ' to verify qualification and move it forward.')

fig2 = figure(2, table(['Criterion', 'What to write down', 'Example for a US B2B software company'], [
    ['<b>Company fit</b>', 'Industry, size, region and any must-have (or must-not-have) trait', 'US companies in logistics, 50 to 500 employees, not current customers'],
    ['<b>The right person</b>', 'The roles that can start a buying conversation, not only the final signer', 'Head of operations, VP of supply chain or a director who reports to them'],
    ['<b>A real reason</b>', 'The problem or trigger that has to be present and confirmed', 'Has said in writing or on the phone that manual tracking is slowing them down'],
    ['<b>Some timing</b>', 'A horizon that makes the conversation worth having now', 'Willing to look at options this quarter or next'],
    ['<b>The meeting itself</b>', 'Format, length and what has to happen for it to count', 'A video call of at least 20 minutes, held with the named person, not rescheduled more than once'],
    ['<b>Who confirms</b>', 'Who accepts or rejects it, and by when', 'Your account executive, within two business days of the call'],
]), 'A one page template for a qualified meeting definition. The example column is illustrative; replace it with your own market. The structure follows the criteria practitioners describe, from '
    + a(SCALE, 'Scale Venture Partners') + ' ("objectively defined need") to ' + a(CLEVERLY, 'Cleverly') + ' (fit, need, authority, timeline and an actual show up).')

fig3 = figure(3, bar_chart('Estimated no-show rate for booked B2B sales meetings, by how the meeting was booked', [
    ('Referral or partner intro', 12),
    ('Inbound demo request', 15),
    ('Cold email, SDR booked', 36),
    ('Cold call, SDR booked', 39),
    ('Outsourced setting agency', 42),
], unit='%', vmax=50, highlight=('Outsourced setting agency',)),
    'Meetings booked by outbound are far more likely to be missed than inbound ones, which is why "held" belongs in the definition. Figures are estimates from '
    + a(FOCUS, 'Focus Digital\'s 2026 no-show report') + ', which counts a no-show when the prospect neither attends nor cancels ahead of time. Some of its channel values are modeled from published ranges, so read them as directional.')

POST = {
    'slug': 'what-is-a-qualified-meeting',
    'title': 'What counts as a qualified meeting? Define it before launch',
    'h1': 'What counts as a <em>qualified</em> meeting? Define it before launch',
    'description': 'A qualified meeting is held with the right person at a fitting company, with a real reason to talk, and accepted by your closer. How to write the definition before outbound starts.',
    'category': 'Outbound',
    'date': '2026-11-30',
    'date_label': 'November 30, 2026',
    'hero_img': 'cover-what-is-a-qualified-meeting',
    'card_img': 'cover-what-is-a-qualified-meeting',
    'card_title': 'What counts as a qualified meeting? Define it before launch',
    'card_text': 'Booked is not held, and held is not qualified. A one page template to agree on what counts before anyone books a meeting for you.',
    'takeaways': [
        'A qualified meeting is a call that actually happened, with the right person at a company that fits, about a real reason to talk, and that your closer accepted afterwards.',
        'Track booked, held and accepted meetings as separate numbers. Reporting them as one is where most disputes with outbound partners start.',
        'Write the definition on one page before launch: company fit, the right person, a real reason, some timing, what the meeting itself must look like and who confirms it.',
        'Define what gets rejected and how disagreements are settled, not only what gets accepted. A definition nobody can challenge is not a definition.',
    ],
    'intro': (
        '<p>Every outbound program, in house or outsourced, eventually gets judged on one number: qualified meetings. The trouble is that the phrase means different things to different people. To the person booking, it can mean anyone who accepted a calendar invite. To the account executive running the call, it means a buyer with a real problem who could become a deal. </p>'
        '<p>This guide is about avoiding that argument. It explains what a qualified meeting is, why booked, held and accepted are three different numbers, the criteria worth writing down, how to handle rejections and disputes, and how to agree on all of it before the first email goes out.</p>'
    ),
    'cta': {
        'inline_lead': 'Starting outbound soon?',
        'inline_text': 'Book a 30 minute call about the Agent Base. We will talk through your market, who you want on your calendar and what a good first meeting looks like for you.',
        'href': CAL,
        'target': EXT,
        'button': 'Book a call',
        'band_label': 'The Agent Base',
        'band_h2': 'Fewer calendar invites. More <em>real</em> conversations.',
        'band_text': 'Scout, Lens, Quill, Relay, Echo and Atlas find accounts with a reason to buy, research them, draft the emails, sort the replies and brief every meeting. Your dedicated Agent Base manager approves every email before it reaches a buyer, and you see each meeting on a live dashboard.',
    },
    'sections': [
        ('short-answer', 'What a qualified meeting is', (
            '<p>A qualified meeting is a sales conversation that actually took place, with a person who can start a buying process, at a company that matches your ideal customer, about a problem you solve, and that your closer accepted as worth pursuing. If any of those parts is missing, it may still be a useful call, but it should not be counted as a qualified meeting.</p>'
            '<p>Most definitions used by sales teams come down to the same handful of checks. ' + a(CLEVERLY, 'Cleverly') + ' sums it up as "ICP fit, a real need, decision-making authority, some timeline, and an actual show-up," and adds that "a calendar slot alone doesn\'t count."</p>'
            '<p>The important word is not "meeting" but "qualified," and qualification is a judgment someone has to make. That is why the best definitions name a person who makes it. In the ' + a(GITLAB, 'GitLab sales handbook') + ', for example, an outbound meeting only becomes an accepted opportunity after the account executive "meets with the prospect to verify and supplement qualification criteria." The person who will work the deal is the one who confirms it is a deal worth working.</p>'
            '<p>One more point that is easy to miss: qualified does not have to mean ready to buy today. ' + a(SCALE, 'Scale Venture Partners') + ' argues that teams should set "the lowest threshold needed to start meaningful sales conversations." Set the bar too high and you will turn away good early conversations; set it too low and your closers will spend their week on calls that go nowhere.</p>'
        )),
        ('three-numbers', 'Booked, held and accepted are three different numbers', (
            '<p>A booked meeting is an accepted calendar invite, a held meeting is one where the buyer showed up, and an accepted meeting is one your closer agreed was qualified. Report them separately, because the gaps between them tell you more about your outbound than any single total.</p>'
            + fig1 +
            '<p>Each gap has a different cause and a different fix:</p>'
            '<ul><li><b>Booked but not held.</b> The buyer did not show up or cancelled late. This points to weak interest, a long gap between booking and the call, or a missing reminder.</li>'
            '<li><b>Held but not accepted.</b> The call happened, but the closer decided it was the wrong company, the wrong person or no real problem. This is a targeting or qualification problem, and the fix is upstream: the list, the research and the questions asked before booking.</li>'
            '<li><b>Accepted but no opportunity.</b> The meeting was a fit, but nothing moved forward. This can be timing, but it can also be the first call itself, so it is worth reviewing with the closer, not only with whoever booked.</li></ul>'
            '<p>' + a(CLEVERLY, 'Cleverly') + ' puts the distinction simply: "Booked just means someone accepted an invite. Qualified means an AE looked at it and said this is a real pipeline." Its advice is to "track booked, held, and qualified as three separate metrics," which is the habit that makes every later conversation easier.</p>'
                    )),
        ('criteria', 'The criteria to write down', (
            '<p>Write down six things: which companies fit, which people count, what reason to talk has to be present, what timing is acceptable, what the meeting itself has to look like, and who confirms it. Keep it to one page, in plain language, with an example for each line.</p>'
            + fig2 +
            '<p>A few notes on each line:</p>'
            '<ul><li><b>Company fit.</b> Be specific about exclusions as well as inclusions.</li>'
            '<li><b>The right person.</b> The first meeting rarely needs the final decision maker. Scale Venture Partners recommends focusing on "the right person/authority" for a first conversation, which is often a director or team lead who feels the problem every day.</li>'
            '<li><b>A real reason.</b> This is the line that separates a qualified meeting from a polite one. Write down what the buyer must have confirmed, in a reply or on the phone, before the meeting is booked: a problem, a project or a trigger you can name.</li>'
            '<li><b>Some timing.</b> Most teams do not need a signed budget for a first call, but they do need a reason to talk this quarter rather than next year.</li>'
            '<li><b>The meeting itself.</b> Format and length matter more than they seem.</li>'
            '<li><b>Who confirms.</b> Name the role and the deadline.</li></ul>'
            '<p>Avoid criteria that nobody can check. "Interested in our solution" sounds reasonable but cannot be verified; "has said manual reporting is a problem this quarter" can.</p>'
        )),
        ('held', 'Why "held" belongs in the definition', (
            '<p>A meeting only counts once it has taken place, because a large share of booked outbound meetings never happen. If you count meetings at the moment of booking, your numbers will look better than your pipeline, and the gap will show up later as frustration with whoever booked them.</p>'
            + fig3 +
            '<p>The pattern in the chart is consistent with what most sales teams see: meetings that the buyer asked for are held far more often than meetings that started with a cold email or a cold call. ' + a(FOCUS, 'Focus Digital') + ' puts the blended no-show rate for booked B2B sales meetings "near 25%," and its estimates for outbound channels are well above that.</p>'
            '<p>Timing matters too. The same report estimates that a meeting set for the same day has a 7% no-show rate, while estimates for meetings booked two weeks out run "anywhere from 42% to 67%."</p>'
            '<p>What this means for your definition:</p>'
            '<ul><li><b>Count held meetings, not booked ones.</b> Booked is a useful leading indicator, but it should not be the number anyone is judged on.</li>'
            '<li><b>Decide how reschedules count.</b> A meeting that moves once and then happens is fine. One that moves three times is a signal about interest.</li>'
            '<li><b>Book closer to the moment.</b> Shorter gaps between reply and meeting, a clear reason for the call in the invite and a short reminder all help more meetings happen.</li></ul>'
        )),
        ('rejections', 'Define what gets rejected, and how disputes are settled', (
            '<p>A good definition also says what happens when a meeting does not qualify: who can reject it, for which reasons, by when, and how a disagreement gets resolved. ' + a(SCALE, 'Scale Venture Partners') + ' puts it directly: "it is equally important to define what sales should reject."</p>'
            '<p>Scale suggests three outcomes for every handoff, which work just as well for outbound meetings:</p>'
            '<ul><li><b>Qualified, opportunity created.</b> The meeting counts and moves into the pipeline.</li>'
            '<li><b>Meets the definition, but no opportunity right now.</b> The meeting counts, and the account goes back to nurture with a note on why and when to follow up.</li>'
            '<li><b>Not qualified.</b> The meeting does not count, and it goes back to whoever booked it with a specific reason.</li></ul>'
                        '<p>Then agree on a dispute path. GitLab\'s handbook, which uses a similar path for credit disputes between its reps, is a useful model: first the people involved talk it through, then their managers decide, and only then does it go to senior leadership. It also ties credit to evidence. Meetings without the required notes and confirmed two way communication "will not be considered for compensation."</p>'
            '<p>A simple rule of thumb: the reason for a rejection should point to a line in the written definition. If it cannot, either the meeting should count or the definition needs a new line, and that change should apply from next month, not to meetings already held.</p>'
        )),
        ('before-launch', 'How to agree on the definition before launch', (
            '<p>Agree on the definition in writing before the first email or call goes out, with the people who book meetings and the people who take them in the same conversation. Changing it after results start coming in always looks like moving the goalposts, to one side or the other.</p>'
            '<p>A practical way to do it:</p>'
            '<ol><li><b>Start from your best deals.</b> Pull your last ten closed deals and write down what was true at the first meeting: company, role, problem, timing. That is your first draft.</li>'
            '<li><b>Ask your closers what wastes their time.</b> The calls they dread are usually the clearest guide to what should be excluded.</li>'
            '<li><b>Fill in the template.</b> Use the six lines from Figure 2, with an example for each. If a line needs a paragraph, it is not specific enough yet.</li>'
            '<li><b>Test it on past meetings.</b> Run your last twenty first meetings through the definition. If the results surprise you, adjust before launch, not after.</li>'
            '<li><b>Agree on reporting.</b> Booked, held and accepted, every week, with rejection reasons attached.</li>'
            '<li><b>Set a review date.</b> Revisit the definition monthly for the first quarter, and apply changes only to future meetings.</li></ol>'
            '<p>If you are hiring an outside partner, this document belongs in the conversation before you sign, not after. Our guide to the <a href="/blog/questions-to-ask-outsourced-sdr-agency">12 questions to ask an outsourced SDR agency</a> covers the other questions worth asking, and <a href="/blog/outsourced-sdr-vs-in-house-sdr">outsourced SDR vs in-house SDR</a> compares the two models.</p>'
                    )),
        ('agent-base', 'How the definition shapes the Agent Base', (
            '<p>In the Agent Base, the qualified meeting definition is not a line in a contract that nobody reads. It shapes what each agent looks for and what your dedicated Agent Base manager approves, so the meetings that reach your calendar are built around it from the first step.</p>'
            '<ul><li><b>Scout</b> and <b>Lens</b> use the company fit and the right person to find and research accounts that show a reason to buy now.</li>'
            ''
            '<li><b>Quill</b> drafts the emails, and your dedicated Agent Base manager reads and approves every one before <b>Relay</b> sends it.</li>'
            '<li><b>Echo</b> reads and sorts every reply. Interested replies go straight to the Agent Base manager, who handles the conversations that need a person.</li>'
            '<li><b>Atlas</b> writes a short brief for each booked meeting: who they are, why we wrote and what to ask. That brief is also how you can check, before the call, whether the meeting matches the definition.</li></ul>'
            '<p>Because every lead, email, reply and booked meeting appears on a live dashboard as it happens, you do not have to wait for a monthly report to see what is landing on your calendar.</p>'
            '<p>The Agent Base starts with about three weeks of setup and email warm up before campaigns go live, which is the natural moment to write and agree on the definition together.</p>'
        )),
    ],
    'conclusion': (
        '<p>A qualified meeting is not a calendar invite. It is a conversation that happened, with the right person at the right company, about a real reason to talk, and that the person who will work the deal accepted. Writing that down before launch is one of the cheapest things you can do to make outbound work, whoever runs it.</p>'
        '<p>To recap:</p>'
        '<ol><li><b>Use one clear definition.</b> Held, right person, fitting company, real reason, accepted by your closer.</li>'
        '<li><b>Track three numbers.</b> Booked, held and accepted, every week, never blended into one.</li>'
        '<li><b>Write six lines.</b> Company fit, person, reason, timing, the meeting itself and who confirms.</li>'
        '<li><b>Count held meetings.</b> Outbound meetings are missed far more often than inbound ones.</li>'
        '<li><b>Define rejections and disputes.</b> Three outcomes, written reasons, a deadline and one final decision maker.</li>'
        '<li><b>Agree before launch.</b> Test the definition on past meetings, and change it only for future ones.</li></ol>'
        '<p>If you want to see how the Agent Base would book meetings against your own definition, <a href="' + CAL + '"' + EXT + '>book a call</a>. We will walk through your market, your best deals and what a good first meeting looks like for your team.</p>'
    ),
    'faq': [
        ('What is a qualified meeting in sales?',
         'A qualified meeting is a sales conversation that actually took place, with a person who can start a buying process, at a company that fits your ideal customer profile, about a problem you solve, and that your account executive accepted as worth pursuing.'),
        ('What is the difference between a booked meeting and a qualified meeting?',
         'A booked meeting is an accepted calendar invite. A qualified meeting has to be held and then accepted by the person running the sales call. Track booked, held and accepted as separate numbers.'),
        ('Does a qualified meeting need the final decision maker?',
         'Usually not. A first meeting needs someone who can start a buying conversation and feels the problem, which is often a director or team lead. Write down which roles count for your market.'),
        ('Is BANT still a good way to qualify meetings?',
         'BANT (budget, authority, need, timeline) is a common starting point, and many teams adapt it. For a first outbound meeting, most teams relax the budget requirement and focus on fit, the right person, a real need and some timing.'),
        ('Who should decide whether a meeting is qualified?',
         'The person who will work the deal, usually the account executive or the founder taking the call, within a short deadline after the meeting. Rejections should cite a specific line in the written definition.'),
        ('Should no-shows count as qualified meetings?',
         'No. A meeting should only count once it has been held. Outbound meetings are missed much more often than inbound ones, so counting at booking makes results look better than the pipeline really is.'),
        ('When should we change our qualified meeting definition?',
         'Review it monthly for the first quarter of outbound, then quarterly. Apply any change only to future meetings, so past results are judged against the definition that was in place when they were booked.'),
    ],
}
