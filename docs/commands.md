# Commands

TextKit has 20 commands. Type the command, any wishes in plain words, then your text:

```text
/rephrase make it short and polite
Send me the file, I need it for the 3 PM call.
```

How you type a command depends on the app: `/textkit:rephrase` in the Claude Code plugin, `/textkit rephrase` with the standalone skill, `$textkit rephrase` in Codex, or `textkit: rephrase` anywhere. Plain requests also work: "Use TextKit to make this more polite." See [platform compatibility](platform-compatibility.md).

Add `--strict` to have a separate agent check the result, where the app supports it.

The results below show the intended behaviour. Your AI model writes the text, so exact wording varies.

## Writing and editing

### /humanize
Makes AI-sounding text read naturally. Leaves good writing alone.

- We are thrilled to announce a revolutionary improvement to our authentication experience. → We've improved how you sign in.
- Great question! The library closes at 8 on Fridays. I hope this helps! → The library closes at 8 on Fridays.
- I liked the design, but checkout still feels confusing. → *(unchanged; it already sounds natural)*

Also try: `/humanize in my voice` with a sample of your writing, `/humanize and show the edits`, or `/humanize review only`.

### /rephrase
Fixes grammar and awkward wording. Same meaning, similar length.

- I have checked this issue and seems like this is happening because of database connection. → I've looked into this issue, and it seems to be caused by the database connection.
- We might deploy on Friday if testing is successful. → If testing goes well, we may deploy on Friday.
- Please contact {{customer_name}} before 5 PM. Ticket ID EC-1234. → Please reach out to {{customer_name}} before 5 PM about ticket EC-1234.

### /short
Cuts words, not information.

- I wanted to inform you that I have completed the implementation of the functionality that we discussed during yesterday's meeting. → I've implemented the feature we discussed yesterday.
- The price is between $1,200 and $1,500 excluding taxes. → $1,200 to $1,500, excluding taxes.
- `/short and more polite`: You need to send the signed contract by Thursday or we lose the slot. → Please send the signed contract by Thursday, or we'll lose the slot.

### /expand
Writes a fuller version without making anything up.

- Deployment is delayed because testing is pending. → The deployment has been delayed because testing is not finished yet. The remaining tests need to be completed before we can go ahead.
- Payment testing is pending. → Testing of the payment process has not been completed yet and is still pending.
- The refund is approved but not yet sent. → Your refund has been approved, but it has not been sent yet.

### /simplify
Uses everyday words and stays correct.

- The database connection pool has been exhausted. → All available database connections are in use.
- The Lambda function timed out because all available database connections were in use. → The function ran out of time because every database connection was already being used.
- Remuneration shall be disbursed biweekly unless the incumbent is on unpaid leave. → You will be paid every two weeks, unless you are on unpaid leave.

### /alternatives
Gives three different versions, or as many as you ask for.

- I will check this and get back to you. → 1. I'll look into this and update you. 2. Let me check, and I'll come back to you. 3. I'm going to look at this and will let you know what I find.
- `/alternatives give me five versions`: Please let me know when you are available. → five numbered versions
- `/alternatives include casual and formal options`: We cannot attend on Saturday. → 1. Sorry, we can't make it Saturday. 2. We won't be able to attend on Saturday. 3. We regret that we are unable to attend on Saturday.

### /summarize
Keeps decisions, risks, deadlines and open items.

- Fix completed. Testing pending. Approval required. → The fix is complete. Testing is still pending, and approval is required.
- `/summarize highlighting action items`, with meeting notes → a one-line outcome, then who does what by when
- `/summarize in Gujarati`: The meeting is on Monday at 11. Please bring the signed form. → સોમવારે 11 વાગ્યે મીટિંગ છે. સહી કરેલું ફોર્મ સાથે લાવજો.

## Translation and vocabulary

### /translate
Translates into the language you name.

- `/translate into Hindi`: Could you please send the report by Monday? → क्या आप सोमवार तक रिपोर्ट भेज सकते हैं?
- `/translate into English`: कल मीटिंग नहीं होगी। → There won't be a meeting tomorrow.
- `/translate into English`: કાલે → "Yesterday" or "tomorrow", depending on the verb around it.

### /gu-en
Gujarati, Roman Gujarati or a mix, into natural English.

- Hu aa issue check kari rahyo chu ane thodi vaar ma tamne update aapish. → I'm looking into the issue and will update you shortly.
- Mane evu lage che ke apde aa approach ek vaar try kari jovi joie. → I think we should give this approach a try.
- તમે મને પહેલાં કહ્યું હોત તો સારું થાત. → It would've been better if you'd told me earlier.

### /en-gu
English into natural Gujarati, in Gujarati script unless you ask for Roman.

- Could you please share the updated document? → તમે અપડેટ કરેલું ડોક્યુમેન્ટ મોકલી આપશો?
- `/en-gu use informal Gujarati`: Are you coming tonight? → તું આજે રાત્રે આવે છે?
- `/en-gu in Roman Gujarati`: I will call you tomorrow after the meeting. → Hu kale meeting pachhi tamne phone karish.

### /romanize
Writes Gujarati or Hindi in Roman letters. Does not translate.

- તમે કેમ છો? → Tame kem chho?
- હું કાલે તમને ફોન કરીશ. → Hu kale tamne phone karish.
- क्या आप कल मीटिंग में आएंगे? → Kya aap kal meeting mein aayenge?

### /meaning
Explains a word, phrase or idiom, or compares two words.

- `/meaning reluctant` → unwilling or hesitant; Gujarati meaning; pronunciation; examples; the pattern "reluctant to do something"
- `/meaning affect vs effect` → the difference in a line each, with examples
- `/meaning dadagiri` → bullying, intimidation, bossing people around, or throwing one's weight around, by context

## Tone

### /casual
- I would like to know whether you are available tomorrow. → Are you free tomorrow?
- Please inform me of your availability tomorrow. → When are you free tomorrow?
- We regret that the picnic has been cancelled owing to rain. → The picnic's off because of the rain, sorry!

### /professional
- I checked this and something is wrong with API. → I've looked into this, and there appears to be a problem with the API.
- cant make it at 3, something came up. 4:30 works? → I'm no longer available at 3:00 because something has come up. Would 4:30 work for you?
- yo the numbers in the march sheet are way off, fix pls → The figures in the March sheet are significantly off. Could you please correct them?

### /friendly
- Please send the document when possible. → Could you send me the document when you get a chance? Thanks!
- Your application is missing page 2. Submit it by Friday. → Your application is almost there. We're just missing page 2. Could you send it by Friday?
- We cannot offer a discount. → Thanks for asking! We can't offer a discount on this one.

### /apology
- I forgot to share the update yesterday. → I'm sorry I forgot to send you the update yesterday.
- The order arrived two days late. → I'm sorry your order arrived two days late.
- `/apology do not admit liability`: Some users saw an error page this morning. → We're sorry for the inconvenience to anyone who saw an error page this morning.

### /diplomatic
- You keep changing the requirements and delaying the project. → The repeated requirement changes are delaying the project. Could we agree on the remaining requirements?
- You have missed three deadlines and we may end the contract. → Three deadlines have now been missed, and we may have to consider ending the contract.
- Your design is hard to read and I don't want to use it. → I found the design hard to read, so I'd prefer not to use it.

### /polite
- Send me the updated document today. → Could you please send me the updated document today?
- Stop calling me after 9 PM. → Please don't call me after 9 PM.
- Payment is mandatory before 1 August. → Please note that payment is required before 1 August.

## Communication

### /email
- Need access to AWS CloudWatch for production investigation. → a short email with a subject, asking for CloudWatch access and saying why
- `/email make it friendly but professional`: Tell Meera the workshop moved from Tuesday to Thursday, same time, room 4. → a note to Meera with the new day, same time, room 4
- Invoice 2207 for $480 is 15 days overdue. Want payment this week. → a firm, courteous reminder with the number, amount and deadline

TextKit writes drafts. It never sends anything, and it leaves the signature out unless you give one.

### /reply
- Message: Can you confirm when we can deploy the feature? Notes: Development completed. Testing pending. Will update tomorrow. → Development is complete, but testing is still pending. I'll send you an update tomorrow.
- `/reply politely decline the invitation`: We'd love to have you speak at our meetup on 6 June! → Thank you for the invitation. Unfortunately, I won't be able to speak on 6 June, but I hope the meetup goes well.
- Can you approve the $3,000 hotel booking by noon? *(no decision given)* → TextKit asks whether you approve, or offers a "yes" and a "no" version
