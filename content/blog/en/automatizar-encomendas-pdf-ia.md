---
titulo: "Orders by email and PDF: how AI moves them into your system without anyone retyping them"
slug: automatizar-encomendas-pdf-ia
tituloSeo: "Automating email and PDF orders with AI"
descricao: "Orders arrive by email as PDFs and someone retypes them into the system. See how AI reads them, checks them and leaves them ready to approve, step by step."
categoria: Automação
data: 2026-12-12
capa: ""
capaAlt: ""
estado: "publicado"
faq:
  - pergunta: "Can the AI misread an order?"
    resposta: "Yes, especially with poor-quality scans or vaguely written requests. That's why checking against your catalogue and human approval are part of the workflow from day one."
  - pergunta: "Every customer sends the PDF in a different format. Does it still work?"
    resposta: "Yes. Current models read formats they have never seen, so there is no need to set up a template per customer. What is worth fine-tuning are the customers with the most confusing orders."
  - pergunta: "Is the order data safe?"
    resposta: "It depends on where and how the workflow runs. Before connecting an AI tool to your orders, check where the data is stored, whether it is used to train models and who can access it."
  - pergunta: "Do I need to change my management software?"
    resposta: "No. The automation connects to what you already use. At worst, it prepares the data for import."
  - pergunta: "How long does it take to get this running?"
    resposta: "It depends on volume, formats and your management software. That timeline comes out of StarMap."
---
In manufacturing, window and door frames, construction and distribution, orders arrive by email and someone types them into the system by hand. Here is how AI handles that part, what your team still decides and where to start.

**Short answer:** automating orders with AI means this: when an email with an order arrives, the AI reads the text and the PDF, pulls out the data (customer, item codes, quantities, deadlines and address), checks it against what you already have in your system and leaves a draft ready. Someone on the team reviews and approves it. You go from opening, reading and typing every order to just confirming it. The cases the AI can't read are flagged for a person to handle.

## How it works today in most companies

The process usually looks like this:

- The customer sends the order by email. Sometimes it's a PDF from their system, sometimes an Excel sheet, and sometimes it's written in the email itself.
- Someone opens the email, downloads the attachment and reads it.
- They type everything into the management software, line by line.
- They confirm with the customer, file the PDF in a folder and pass the order to production or the warehouse.

Nobody sees this as a problem, because each order only takes a few minutes. The problem shows up when you add up all the orders in a week.

## What retyping orders by hand costs

Do the maths with your own numbers. If the team receives 20 orders a day and each one takes 10 minutes to enter, that's more than 3 hours a day, almost half a job spent just copying.

Then there are the errors. When people type by hand, there is always a swapped item code, an extra zero or a misread date. On the order, a mistake like this looks small. It only shows up later, when the wrong material arrives, the quantity falls short or the truck leaves for the old address.

There's also the waiting time. An order that arrives at 5:55 pm on Friday only goes into the system on Monday. Until then, nobody in production knows it exists.

## What AI can read

Current AI models read documents they have never seen. There is no need to build a template for each customer. They work with:

- **System-generated PDFs:** the easiest case, because the text is clean and organised.
- **Scanned PDFs or photos:** these work too, but need more checking.
- **Excel or CSV:** every customer sends different columns, and the AI works out which is which.
- **Text in the email body**, such as "send me 40 profiles like last time": the AI understands the request, but the "like last time" part has to be confirmed in the order history or by a person.
- **Delivery notes, purchase orders and quote requests:** the logic is the same, only the destination of the data changes.

## How it works inside, step by step

This is what happens between the email arriving and the order appearing in your system:

1. **An inbox just for orders.** Customers send to orders@ (or the workflow watches the inbox you already use). That way, the automation only reads orders.
2. **The AI reads the email and the attachment.** It pulls out the fields you define: customer, the customer's order number, item codes, quantities, deadline and delivery address.
3. **Checking against your data.** This is the step most people skip and the one that matters most. Does the customer exist in your database? Do the item codes exist in your catalogue? Does the price match that customer's price list? If anything fails, the order doesn't go through on its own.
4. **A draft in the system.** The data goes into the management software as a draft, not as a confirmed order.
5. **A person approves.** They open the draft, compare it with the PDF next to it and confirm. If everything is right, it takes seconds.
6. **The rest happens on its own.** The confirmation goes to the customer, the PDF goes to the right folder and production or the warehouse gets notified.

Orders the AI can't read with confidence go to a separate list, with the reason shown: "item code not found", "price differs from list", "attachment unreadable".

## A published case

A mechanical parts manufacturer in Hamburg, Germany, received 30 to 40 PDF orders a day, and each one took 15 to 20 minutes to enter into the system. They built a workflow similar to the one above. The AI reads the order and creates a draft invoice, and at the end of the day a staff member reviews everything, about a minute and a half per order.

The most important point of this case is that the workflow sends nothing without a person seeing it first. That's how you should start.

## What stays with your team

AI takes away the copying. The decisions stay with the team:

- Accepting a deadline production can't meet.
- Giving a special price or a discount that isn't on the price list.
- Replying to the customer who changed the order three times.
- Handling everything on the exceptions list.

Whoever spends the morning retyping orders today gets that time back for customers and for the problems only a person can solve.

## What if my software has no integration?

It depends on the software. PHC, Primavera, Sage and Moloni are the most common in the Portuguese companies I talk to. Each one receives data in its own way:

- **If it has an API**, the order goes straight in as a draft.
- **If it accepts file imports**, the automation prepares the file in the right format and the team imports it in one click.
- **If it accepts neither**, the data is organised in a sheet or a dashboard, ready to copy, which is already much faster than reading every PDF.

This is checked in the diagnosis, before a single euro is spent on the automation. On data safety, also read [How to automate with AI without putting your company's data at risk](/blog/automacao-ia-seguranca-dados-pme).

## Where to start

1. **[StarMap](/starmap):** we map how many orders you receive, in which formats, how long they take and where errors creep in. At the end you know whether automating pays off, and by how much.
2. **[StarCadence](/starcadence):** we build the workflow, first with the 2 or 3 customers who order most, with human approval on everything.
3. **[StarOrbit](/starorbit):** we follow the workflow every month, adjust to new formats and extend it to more customers.

Before you automate, see where your team's time goes.
