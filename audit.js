(function () {
  var jobs = {
    estate: { name: "estate or letting agent", list: [
      ["Portal enquiries, logged and answered", "Every Rightmove, Zoopla or website enquiry lands in one tracker with a reply drafted, ready to check."],
      ["Viewing confirmations and reminders", "Booked viewings trigger confirmation and reminder emails, so fewer people forget to turn up."],
      ["Vendor and landlord updates", "Regular progress emails drafted from your tracker, instead of written from scratch each week."]
    ]},
    recruit: { name: "recruiter", list: [
      ["Applications into your CRM", "New applications are logged with the key details pulled out, so nobody re-types a CV."],
      ["Interview scheduling emails", "Invites, confirmations and reminders drafted from one place."],
      ["Client shortlist updates", "Shortlists and status updates drafted for clients from what's already in your system."]
    ]},
    shop: { name: "online shop", list: [
      ["Customer questions, sorted and drafted", "Order, delivery and stock questions are sorted by type, with replies drafted from your own answers."],
      ["Returns logged automatically", "Return requests are recorded with the order details, so nothing is tracked on sticky notes."],
      ["Stock and reorder alerts", "Low stock is flagged early, with a reorder email to your supplier ready to send."]
    ]},
    trades: { name: "trades or construction business", list: [
      ["Quote requests captured", "Job details from calls, emails and forms are gathered in one place as they arrive."],
      ["Quotes built from your price list", "Your rates and templates turn job details into a consistent quote, with the sums done."],
      ["Quote and invoice follow-ups", "Unanswered quotes and unpaid invoices are flagged, with polite chasers drafted for you."]
    ]},
    pro: { name: "professional services firm", list: [
      ["New client enquiries", "Enquiries are logged and given a draft reply, so a promising client never waits."],
      ["Onboarding documents", "Engagement letters and welcome packs filled in from your templates and the client's details."],
      ["Chasing for missing information", "Clients who owe you documents get a reminder before it holds up the work."]
    ]},
    other: { name: "business", list: [
      ["Enquiries, logged and answered", "New enquiries are captured in a tracker with a reply drafted, ready to check."],
      ["Quotes and documents", "Your templates and prices turn details into consistent documents automatically."],
      ["Follow-ups and reminders", "Open quotes, invoices and promised call-backs are tracked, with reminders when they're due."]
    ]}
  };

  var form = document.getElementById("audit");
  var send = document.getElementById("send");
  var baseHref = send.getAttribute("href");
  var $ = function (id) { return document.getElementById(id); };

  function render() {
    var type = form.querySelector("input[name=type]:checked").value;
    var v = +$("volume").value, m = +$("minutes").value, c = +$("chase").value;
    $("volumeOut").textContent = v;
    $("minutesOut").textContent = m;
    $("chaseOut").textContent = c;

    var data = jobs[type];
    var ol = $("jobs");
    ol.replaceChildren();
    data.list.forEach(function (j) {
      var li = document.createElement("li");
      var wrap = document.createElement("div");
      var s = document.createElement("strong"); s.textContent = j[0];
      var p = document.createElement("span"); p.textContent = j[1];
      wrap.append(s, p); li.append(wrap); ol.append(li);
    });
    $("resultTitle").textContent = "Where I'd start for " + (/^[aeiou]/.test(data.name) ? "an " : "a ") + data.name;

    var monthly = (v * m / 60 + c) * 52 / 12;
    var rounded = monthly < 10 ? Math.round(monthly * 2) / 2 : Math.round(monthly);
    $("hours").textContent = rounded + (rounded === 1 ? " hour" : " hours");

    var body = "Hi Lewis,\n\nI tried the admin audit on your website.\n\n" +
      "Business: " + data.name.charAt(0).toUpperCase() + data.name.slice(1) + "\n" +
      "New enquiries, orders or applications a week: " + v + "\n" +
      "Minutes each to log and reply: " + m + "\n" +
      "Hours a week chasing: " + c + "\n" +
      "Rough monthly time: " + rounded + " hours\n\n" +
      "What I'd most like to stop doing:\n\n";
    send.setAttribute("href", baseHref + "&body=" + encodeURIComponent(body));
  }

  form.addEventListener("input", render);
  form.addEventListener("change", render);
  render();
})();
