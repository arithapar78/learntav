"""Privacy Policy, Cookie Policy and Terms. Plain-language drafts that describe
only what the site and products verifiably do. They are NOT legal advice and
need review by a qualified professional before being relied on."""
from lib import *

UPDATED = 'November 11, 2026'

# Underline links in the text, and keep linked headings clear of the fixed header.
STYLE = '\n    <style>.legal-content a { text-decoration: underline; } .legal-content h2[id] { scroll-margin-top: 6rem; }</style>'


def page(path, title, desc, h1, sub, body, updated=UPDATED):
    h = head(f'{title} | LearnTAV', desc, path, 2, extra_head=STYLE)
    h += f'''
    <section class="page-header">
        <div class="container">
            <div class="page-header-content">
                <h1 class="page-title">{h1}</h1>
                <p class="page-description">{sub}</p>
            </div>
        </div>
    </section>

    <section class="programs">
        <div class="container">
            <div class="legal-content">
                <div class="legal-updated"><strong>Last updated:</strong> {updated}</div>
{body}
            </div>
        </div>
    </section>
'''
    h += foot(2)
    write(path + 'index.html', h)


PRIVACY = '''
                <p>This policy explains what LearnTAV collects through this website and what we do with it. It covers learntav.com only. Our products have their own policies: see the <a href="https://trophy-case-trophy-case.vercel.app/privacy.html" target="_blank" rel="noopener noreferrer">Kleos privacy policy</a> and the <a href="../../ai-tools/power-tracker/privacy.html">EcoPrompt privacy policy</a>.</p>

                <h2>1. What we collect</h2>
                <h3>Vibe Coding 101</h3>
                <p>You can watch the course without an account. We count how many people start the course and how many complete each AI path. When certificates open, we will also count how many completions were paid. The totals, without dates or payments, are public on our <a href="../../education/vibe-coding-101/progress/index.html">course progress page</a>. Each count is a plain tally for the day: it has no name, no ID and nothing that links it to you. We don&rsquo;t collect which videos you watch. Your progress, the path you chose and the name you type on the certificate page stay in your browser. Certificate payment isn&rsquo;t open yet, so we don&rsquo;t ask for payment details. We will update this page before it opens.</p>
                <h3>Messages and other forms</h3>
                <p>If you email us, or use one of our contact, consulting or sign-up forms hosted by Google Forms, we receive the information you provide.</p>
                <h3>Technical information</h3>
                <p>Like any website, our hosting provider and the third-party services below may process technical data such as your IP address and browser type when your device connects. Apart from the Vibe Coding 101 counts above, we do not use analytics, and we do not use advertising trackers.</p>

                <h2>2. How we use it</h2>
                <ul>
                    <li>To reply to you</li>
                    <li>To run our consulting work and the requests you send us</li>
                    <li>To keep the website working</li>
                </ul>

                <h2>3. Who processes it</h2>
                <p>We do not sell your personal information. We use these services to operate the website:</p>
                <ul>
                    <li><strong>Formspree</strong> received course inquiries sent through our old sign-up form, which is now closed, and forwarded them to our email inbox.</li>
                    <li><strong>Google</strong> provides Google Forms (some sign-up and contact forms). The EcoPrompt pages also load EcoPrompt&rsquo;s combined savings numbers from our service on Google Cloud.</li>
                    <li><strong>Supabase</strong> stores the Vibe Coding 101 counts. Like any online service, it can see your IP address when your browser sends a count. We don&rsquo;t save it with the count.</li>
                    <li>Our <strong>hosting provider</strong> serves the website.</li>
                </ul>
                <p>We may also disclose information when required by law.</p>

                <h2>4. Storage on your device</h2>
                <p>The website stores your light or dark display choice, and your Vibe Coding 101 progress, in your browser&rsquo;s local storage. We do not set cookies of our own. See the <a href="../cookies/index.html">Cookie Policy</a>.</p>

                <h2>5. How long we keep it</h2>
                <p>We keep contact information, including past course inquiries, for as long as we need it to respond to you. You can ask us to delete your information at any time by emailing us.</p>

                <h2>6. Young learners</h2>
                <p>Anyone can watch our videos, and watching doesn&rsquo;t need any personal information. If you are under 18, please ask a parent or guardian to contact us for you. If you believe a child has given us personal information without a parent or guardian&rsquo;s knowledge, email us and we will delete it.</p>

                <h2>7. Security</h2>
                <p>We rely on reputable third-party services and encrypted connections. No method of transmission or storage is completely secure, so we cannot guarantee absolute security.</p>

                <h2>8. Your choices</h2>
                <p>You can ask to see, correct or delete the information we hold about you by emailing us.</p>

                <h2>9. Changes</h2>
                <p>If we change this policy, we will update the date above.</p>

                <h2>Contact</h2>
                <p>Email <a href="mailto:hello@learntav.com">hello@learntav.com</a>.</p>
'''

COOKIES = '''
                <h2>What we use</h2>
                <p>This website does not set cookies of its own. It currently uses no analytics cookies and no advertising cookies.</p>
                <p>It stores two items in your browser&rsquo;s local storage: <code>theme</code> remembers whether you chose light or dark display, and <code>vc101</code> remembers your Vibe Coding 101 path, the videos you watched, and whether this browser has been counted. These items stay on your device. When you start the course or complete a path, your browser adds one to an anonymous count, as the <a href="../privacy/index.html">Privacy Policy</a> explains. You can clear them in your browser settings.</p>

                <h2>Third-party services</h2>
                <p>Some pages link to services run by others, such as Google Forms, the Chrome Web Store, Kleos, YouTube, Instagram and Facebook. When you visit those, they may set their own cookies under their own policies.</p>

                <h2>Changes</h2>
                <p>If we add analytics or any other cookie in the future, we will update this page first.</p>

                <h2>Questions</h2>
                <p>Email <a href="mailto:hello@learntav.com">hello@learntav.com</a>.</p>
'''

TERMS = '''
                <p>These are the rules for using LearnTAV&rsquo;s website, products, courses and services, in plain words. LearnTAV is run by LearnTAV LLC (&ldquo;LearnTAV&rdquo;, &ldquo;we&rdquo; or &ldquo;us&rdquo;). By using anything listed here, you agree to these terms. If you do not agree, please do not use them.</p>

                <h2>The short version</h2>
                <ul>
                    <li>EcoPrompt is free, and its energy and water numbers are estimates.</li>
                    <li>Kleos is for students and parents. Accounts, AI and STEAM Buddies are for ages 13 and up.</li>
                    <li>AI can be wrong, so check anything important.</li>
                    <li>If you are under 18, a parent or guardian needs to agree to these terms for you.</li>
                    <li>Vibe Coding 101 is free to watch. The certificate is optional and costs $1.99.</li>
                </ul>
                <p>This list is only a guide. The full terms below are what apply.</p>

                <h2>1. What these terms cover</h2>
                <ul>
                    <li>This website, learntav.com, and its free guides, articles and resources</li>
                    <li><strong>EcoPrompt</strong>, the Chrome extension and the desktop app</li>
                    <li><strong>Kleos</strong>, the achievement app, including Scout and STEAM Buddies</li>
                    <li><strong>Courses</strong>, such as Vibe Coding 101</li>
                    <li><strong>Custom builds and consulting</strong></li>
                    <li>Anything else we release that links to these terms</li>
                </ul>
                <p>Kleos also has its own <a href="https://trophy-case-trophy-case.vercel.app/terms.html" target="_blank" rel="noopener noreferrer">Kleos terms</a>. If they say something different from this page about Kleos, the Kleos terms apply. If we sign a written agreement with you for a project, that agreement comes first for that project.</p>

                <h2>2. Age and parents</h2>
                <p>If you are under 18, go through these terms with a parent or guardian, who must agree to them for you. Any payment must be made by an adult.</p>
                <p>If you are a parent or guardian and you let a child use our products or join a course, you agree to these terms for them and are responsible for how they use them.</p>

                <h2 id="ecoprompt">3. EcoPrompt</h2>
                <ul>
                    <li><strong>Using it.</strong> EcoPrompt is free. You may install and use it for personal, school or work use. You may not sell it or pass off a copy as your own.</li>
                    <li><strong>Numbers are estimates.</strong> Energy, water, carbon and token figures come from simple models. They are not measurements, so do not rely on them for billing, official reports or environmental claims.</li>
                    <li><strong>Check shortened prompts.</strong> The optimizer removes and replaces words. It can change what you meant, so read the result before you use it. You are responsible for what you send to an AI tool.</li>
                    <li><strong>Other companies&rsquo; AI tools.</strong> EcoPrompt works alongside AI tools we do not run. Their own terms apply when you use them, and mentioning them does not mean they endorse us.</li>
                    <li><strong>Your computer.</strong> Get EcoPrompt only from the Chrome Web Store or the links on this website. You can uninstall it at any time.</li>
                </ul>
                <p>The <a href="../../ai-tools/power-tracker/privacy.html">EcoPrompt privacy policy</a> explains what it collects.</p>

                <h2 id="kleos">4. Kleos</h2>
                <ul>
                    <li><strong>Who can use it.</strong> Anyone can save achievements on their own device. Accounts, AI features and STEAM Buddies are only for people 13 and older.</li>
                    <li><strong>Keep a backup.</strong> Your achievements are stored on your device, not with us. If you lose the device or clear the browser, we cannot get them back.</li>
                    <li><strong>No college promises.</strong> Rankings, r&eacute;sum&eacute; help, essay feedback and college lists are ideas and estimates. Kleos is not a college counselor and cannot promise admission, a job or an award. Check deadlines and requirements with the school.</li>
                    <li><strong>Be truthful.</strong> You are responsible for making sure that what you put in a r&eacute;sum&eacute; or application is accurate and is your own work.</li>
                </ul>
                <h3>STEAM Buddies</h3>
                <ul>
                    <li>Be kind and honest. No bullying, sexual content, pressure or anything illegal.</li>
                    <li>Keep the conversation in the app. Do not ask for or share contact details, addresses, photos or a place to meet.</li>
                    <li>An adult reads messages before they are delivered, and can end a chat or remove someone who breaks the rules. No review catches everything, so tell us at <a href="mailto:hello@learntav.com">hello@learntav.com</a> if something feels wrong.</li>
                    <li>Buddies are volunteers sharing their own experience. They are not teachers, counselors or therapists.</li>
                    <li>Nobody watches chats around the clock. If someone is in danger, call your local emergency number.</li>
                </ul>
                <h3>Paid plans</h3>
                <p>STEAM Buddies has optional paid plans. If you buy one, you see the price before you pay, and it renews every month until you cancel. You can cancel at any time in Settings or by emailing us, and you keep the plan until the end of the month you paid for. The <a href="https://trophy-case-trophy-case.vercel.app/terms.html" target="_blank" rel="noopener noreferrer">Kleos terms</a> list the current prices, say whether payment is open yet, and give the full details.</p>
                <p>The <a href="https://trophy-case-trophy-case.vercel.app/privacy.html" target="_blank" rel="noopener noreferrer">Kleos privacy policy</a> explains what is stored and who can see it.</p>

                <h2 id="courses">5. Courses</h2>
                <ul>
                    <li><strong>Free to watch.</strong> Vibe Coding 101 is a set of online videos. You can watch them for free, for your own learning. Please don&rsquo;t copy, re-upload or sell them.</li>
                    <li><strong>Videos can change.</strong> We may add, update or remove videos. AI tools change quickly, so what you see in a tool may differ from the video.</li>
                    <li><strong>Other companies&rsquo; AI tools.</strong> The course covers Claude, ChatGPT and Gemini. We don&rsquo;t run them and they don&rsquo;t endorse us. Their own terms, prices and age limits apply when you use them.</li>
                    <li><strong>The certificate.</strong> It shows that you finished the videos. It costs $1.99, once, and it&rsquo;s optional. It is not a degree, a license or school credit. Payment isn&rsquo;t open yet, so nobody is charged today.</li>
                    <li><strong>Results vary.</strong> We do not guarantee a completed app or any other result.</li>
                    <li><strong>Your project is yours.</strong> You own the work you create while learning.</li>
                </ul>
                <h3 id="refunds">Certificate refunds</h3>
                <p>Once payment opens, you can get a full refund for a certificate within 14 days of buying it, for any reason. Email <a href="mailto:hello@learntav.com">hello@learntav.com</a>, and we will send it back the same way you paid.</p>
                <p>If you booked a course with us before December 31, 2026, the terms and refund policy from when you booked still apply to it.</p>

                <h2>6. Custom builds and consulting</h2>
                <p>We scope and quote each project individually. The price, timeline, what we deliver and who owns it are whatever we agree with you in writing. Asking for a quote does not commit either of us.</p>

                <h2>7. AI features</h2>
                <p>Some of our products and courses use AI. AI can be wrong, out of date or biased, and its answers are not professional advice of any kind. Check anything important before you act on it.</p>

                <h2>8. Your content</h2>
                <p>What you write, upload or create stays yours. You let us use it only as needed to run the feature or service you asked for. Please share only things you have the right to share.</p>

                <h2>9. Rules for everyone</h2>
                <p>When you use anything we make, please do not:</p>
                <ul>
                    <li>break the law or harm, harass or impersonate anyone</li>
                    <li>try to get into our systems or another person&rsquo;s account without permission</li>
                    <li>send spam, spread malware, or run scripts that overload our services</li>
                    <li>copy and resell our products or content without permission</li>
                </ul>
                <p>If you break these terms, we may limit or end your access. You can stop using our products at any time.</p>

                <h2>10. What belongs to us</h2>
                <p>The LearnTAV, EcoPrompt and Kleos names, logos, software, text and graphics belong to LearnTAV or its licensors. These terms let you use them as described here, but do not transfer ownership to you. Parts made by others, such as fonts, stay under their own licenses.</p>

                <h2>11. Other companies&rsquo; services</h2>
                <p>Our products and website link to or rely on services run by others, such as Google, GitHub, Anthropic and Stripe. Their own terms apply to those services, and we do not control them.</p>

                <h2>12. No guarantees</h2>
                <p>We work to keep everything running and correct, but as far as the law allows, we provide our website, products and content &ldquo;as is&rdquo; and &ldquo;as available&rdquo;, without warranties of any kind. This includes any implied warranties of merchantability, fitness for a particular purpose and non-infringement. Our products may change, stop or contain mistakes.</p>

                <h2>13. Limits on our responsibility</h2>
                <p>As far as the law allows, LearnTAV is not responsible for indirect or consequential losses, or for lost data, profits or opportunities, that come from using our website, products or services.</p>
                <p>Nothing in these terms takes away rights that the law says cannot be taken away, including your rights as a consumer.</p>

                <h2>14. Which law applies</h2>
                <p>The laws of Massachusetts, USA, apply to these terms. If you live somewhere else, you keep any consumer protections that your local law says cannot be taken away. If something goes wrong, please email us first so we can try to fix it.</p>

                <h2>15. Changes to these terms</h2>
                <p>We may update these terms, and we will change the date at the top when we do. The new terms apply from that date and do not change what you already paid for. If you keep using our products after that, the new terms apply to you.</p>

                <h2>Contact</h2>
                <p>LearnTAV LLC. Questions, or a problem to report? Email <a href="mailto:hello@learntav.com">hello@learntav.com</a>. Our <a href="../privacy/index.html">Privacy Policy</a> and <a href="../cookies/index.html">Cookie Policy</a> cover how this website handles information.</p>
'''

page('legal/privacy/', 'Privacy Policy', 'How LearnTAV handles information collected through learntav.com.', 'Privacy Policy', 'What we collect through this website and how we use it.', PRIVACY, updated='January 1, 2027')
page('legal/cookies/', 'Cookie Policy', 'LearnTAV does not set cookies of its own and currently uses no analytics or advertising cookies.', 'Cookie Policy', 'How this website uses cookies and browser storage.', COOKIES, updated='January 1, 2027')
page('legal/terms/', 'Terms of Service', 'Terms for using the LearnTAV website, EcoPrompt, Kleos, courses and consulting.', 'Terms of Service', 'The rules for using our website, EcoPrompt, Kleos, courses and consulting.', TERMS, updated='December 31, 2026')
print('legal ok')
