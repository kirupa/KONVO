# Event Capturing and Bubbling in JavaScript

When we click on a button, it seems pretty reasonable to assume that the button is the one and only element that hears about our click. The button gets clicked, the listener on the button runs, and we all go home. As it turns out, the browser sees things differently. A single click is something a whole bunch of elements get told about, and the browser tells them in a very specific order. It's a bit like this:

[Levity: a small "Like" button being clicked by a mouse pointer, while the card around it, the page body, and a big window frame all lean in with cupped hands to their ears, gossiping "Did you hear? Somebody clicked!" Alt: cartoon of a clicked button surrounded by nosy parent elements who are all eavesdropping on the click.]

If you've ever had a click listener on a parent element run when you didn't expect it, or had two listeners run in an order that made no sense, this order is the reason. In this article, we'll follow the path a click takes through our page so that the behavior of our event listeners stops being a mystery.

Onwards!

## Meet Our Example

To see what is going on, we are going to use a small page made up of a few elements nested inside each other. Here is the HTML for our page:

```html
<!DOCTYPE html>
<html>
<head>
  <title>Pizza of the Day</title>
</head>
<body>
  <main>
    <div class="card">
      <h2>Pizza of the Day</h2>
      <button id="like">Like</button>
      <button id="share">Share</button>
    </div>
  </main>
</body>
</html>
```

Our **Like** button sits inside a `div` with a class of `card`. Our card sits inside `main`, which sits inside `body`, which sits inside `html`. When the browser reads this HTML, the browser turns all of these elements into a tree of objects in memory (aka the DOM). Above all of that sits the `window` object. The `window` isn't an element, but the `window` is going to play a big part in our story, so we will draw it at the very top. Our tree looks as follows:

[Diagram: a vertical tree. At the top, a dashed box labeled "window". Below it, "document", then "html". From "html", two branches: "head" on the left and "body" on the right. Below "body" is "main", below "main" is "div.card", and "div.card" has three children side by side: "h2", "button#like", and "button#share". All boxes are gray with black labels. Alt: tree diagram of our page, from window at the top down to the h2, Like button, and Share button at the bottom.]

Right now, nothing is happening. No one has clicked anything, and our page is just sitting there looking delicious.

## Who Hears the Click?

Let's add a click event listener to three of these elements. We will listen for clicks on our Like button, on our card, and on our body:

[Diagram: the same tree as before. Small blue ear icons are attached to "button#like", "div.card", and "body". All other boxes stay gray with no icon. Alt: our tree with listener icons on the Like button, the card, and the body.]

Now, what happens when we click on our Like button? The obvious answer is that the listener on our button runs, and that's the end of it. The real answer is that all three listeners run. The listener on our card runs even though we never clicked on the card itself (well, we sorta kinda did, since our button lives inside the card), and the listener on our body runs too.

To understand why all three listeners run, and in what order, we need to follow our click on the trip it takes through our tree. This trip has a part where the click goes down our tree and a part where the click comes back up.

## The Trip Down

When we click on our Like button, the browser doesn't start at the button. The browser starts at the very top, with our `window` object:

[Diagram: the same tree with listener icons. The "window" box is filled orange and has a small lightning bolt labeled "click". A short orange arrow points from "window" toward "document". Everything else stays gray. Alt: the click event starting its trip at the window object at the top of our tree.]

From `window`, the click event travels down one level to `document`:

[Diagram: the same tree. "window" is now pale orange with a check mark, "document" is filled bright orange, and an orange arrow points from "document" toward "html". Alt: the click event moving down from window to document.]

We'll go a bit faster now. The event keeps moving down through `html`, `body`, and `main`, visiting each element along the way:

[Diagram: the same tree. "window", "document", "html", "body", and "main" are pale orange with check marks, connected by a continuous orange arrow path. The ear icon on "body" is gray with a small "zzz" next to it to show it did not run. "head" stays gray because it is not on the path. Alt: the click event passing through html, body, and main, with the body listener staying quiet.]

Notice that our body has a listener, but the body listener doesn't run yet. Hold on to that detail, because we will come back to it in a bit.

Next, the event arrives at our card. From our card, the event takes one more step down and arrives at the element we actually clicked, our Like button:

[Diagram: the same tree. The orange path now runs all the way from "window" down to "button#like". "div.card" has a gray ear with "zzz". "button#like" is filled bright orange, its ear icon is lit up blue with a "runs!" label, and a tag next to it reads "target". "h2" and "button#share" stay gray. Alt: the click event arriving at the Like button, where the button listener runs.]

What we just watched is our click event starting at the top of our tree and making the trip down to the clicked element, stopping at each ancestor along the way. The browser calls this downward leg the **capturing phase**. When the event reaches our button, we are in the **target phase**, and our button is known as the **event target** (the element where the click really happened).

Our Like button finally gets its moment, and the listener we attached to our button runs.

## The Trip Back Up

Our event isn't done yet. From our button, the event turns around and climbs back up the same path it came down. The first stop on the way up is our card:

[Diagram: the same tree. A green arrow now points upward from "button#like" to "div.card". The ear icon on "div.card" is lit up blue with a "runs!" label. The orange downward path is still visible but faded. Alt: the click event climbing from the Like button back up to the card, where the card listener runs.]

Our card has a click listener, and this time, the card listener runs. The event keeps climbing to `main`, which has no listener, so nothing happens there. The next stop is `body`:

[Diagram: the same tree. The green upward path continues from "div.card" through "main" to "body". "main" has a green check mark and no icon. The ear icon on "body" is lit up blue with a "runs!" label. Alt: the click event climbing through main to the body, where the body listener runs.]

Our body listener runs here. From `body`, the event continues past `html` and `document` and finishes its trip at `window`:

[Diagram: the same tree. The green upward path now runs from "button#like" all the way to "window", with green check marks on every box along the path. The three ear icons on the Like button, card, and body are all lit blue. Alt: the click event completing its trip back up to the window, with all three listeners having run.]

This upward leg, where our event rises from the target through all of the target's ancestors (like a bubble rising to the top of a glass of soda), is called the **bubbling phase**. The bubbling phase is where our card and body listeners ran, and the bubbling phase is why clicking on our button also tells our card and our body about the click.

## The Whole Trip in One Picture

If we put the trip down and the trip back up together, the full journey our click takes looks as follows:

[Diagram: a U-shaped path. The left side of the U lists "window", "document", "html", "body", "main", and "div.card" from top to bottom with an orange downward arrow labeled "1. capturing phase". The bottom of the U is "button#like", labeled "2. target phase". The right side of the U lists the same elements from bottom to top with a green upward arrow labeled "3. bubbling phase". Blue ear icons appear at the bottom on the button and on the right side next to "div.card" and "body". Alt: U-shaped diagram showing the click going down through the capturing phase, hitting the target, and bubbling back up, with listeners firing on the way up.]

All of the events that get fired at an element in our DOM go through these phases, in this order:

- The capturing phase, where the event travels from `window` down to the parent of the target.
- The target phase, where the event arrives at the element that was actually clicked.
- The bubbling phase, where the event travels from the target back up to `window`.

Inside a listener, we can check which phase we are in by looking at the `eventPhase` property on our event. The value is **1** during capturing, **2** at the target, and **3** during bubbling.

> **Note: Not All Events Bubble**
> A handful of events, such as `focus`, `blur`, `mouseenter`, and `mouseleave`, skip the bubbling phase. These events still travel down during the capturing phase, but they don't climb back up. If we need focus events that bubble, `focusin` and `focusout` are the versions that do. We can check the `bubbles` property on any event to know for sure.

If all of this down-and-back-up business reminds you of Jules Verne's *Journey to the Center of the Earth*, you aren't wrong. The difference is that Verne's explorers climb down into a volcano in Iceland and get blasted back out of a different volcano in Italy. Our click event is a lot more boring than that, since the event always climbs back up the same path it took on the way down:

[Levity: a tiny mouse-cursor explorer in a pith helmet climbing down a rope into a volcano labeled "div.card", next to a sign reading "Exit: same way you came in. No Stromboli shortcuts." Alt: cartoon cursor explorer descending into a volcano, with a sign saying the only way out is back up the same path.]

## Listening on the Trip Down

By now, we have seen that all of our listeners ran during the target phase or the bubbling phase. None of them ran on the trip down. Why is that?

The reason is that `addEventListener` listens during the bubbling phase by default. If we want a listener to run during the capturing phase instead, we pass in a third argument. Below is a version of our example where we listen on our card twice (once for each phase) and log the phase our event is in:

```javascript
let body = document.body;
let card = document.querySelector(".card");
let likeButton = document.querySelector("#like");

body.addEventListener("click", function (event) {
  console.log("body (bubbling), phase:", event.eventPhase);
});

card.addEventListener("click", function (event) {
  console.log("card (bubbling), phase:", event.eventPhase);
});

card.addEventListener("click", function (event) {
  console.log("card (capturing), phase:", event.eventPhase);
}, { capture: true });

likeButton.addEventListener("click", function (event) {
  console.log("button, phase:", event.eventPhase);
});
```

When we click on our Like button, this is what shows up in our console:

```
card (capturing), phase: 1
button, phase: 2
card (bubbling), phase: 3
body (bubbling), phase: 3
```

Take a look at the first line. Our capturing listener on the card runs first, even though we added the capturing listener after the bubbling one. The card hears about the click on the trip down, before our button knows anything happened. The rest of our listeners run on the trip back up, in the order the event reaches each element. Here is that order drawn on our U-shaped path:

[Diagram: the same U-shaped path as before. On the left side, "div.card" has a blue ear with a badge "1". At the bottom, "button#like" has a badge "2". On the right side, "div.card" has a badge "3" and "body" has a badge "4". All other elements have no badge. Alt: U-shaped path with numbered badges showing the card capturing listener first, the button second, the card bubbling listener third, and the body fourth.]

Older code often passes in a plain `true` as the third argument instead of `{ capture: true }`, and that does the same thing. In practice, we'll reach for the bubbling phase most of the time. Capturing is handy when a parent element needs to see an event before the children get a chance to react, such as when we want to ignore all clicks while a loading spinner is showing.

## Stopping the Trip Early

Sometimes we don't want our event to keep traveling. Let's say that clicking on our card opens the full pizza recipe, but clicking on our Like button should just like the pizza without opening anything. Because of bubbling, clicking on our Like button also runs the card's listener, so the recipe opens anyway. That is a bit annoying.

To fix this, we can call `stopPropagation` on the event inside our button's listener:

```javascript
likeButton.addEventListener("click", function (event) {
  event.stopPropagation();
  console.log("Liked!");
});
```

When we click on our Like button now, the event stops at our button and never makes the trip back up:

[Diagram: the U-shaped path. The left side and the "button#like" target are drawn normally. A red stop sign sits on "button#like". The entire right side of the U is faded and crossed out, and the ear icons on the right-side "div.card" and "body" are gray. Alt: the click event stopping at the Like button, with the bubbling phase crossed out so the card and body never hear about the click.]

One detail to keep in mind is that `stopPropagation` keeps the event from moving on to other elements, but other listeners on the same element still run. If we want to stop those listeners too, we use `stopImmediatePropagation` instead.

The other detail is more of a warning. Calling `stopPropagation` hides the click from all of the code higher up in our tree, and some of that code may not be ours. Analytics scripts and the code that closes a dropdown menu (when we click outside of the menu) often listen on `document`, and those listeners never hear about the click. There is a gentler way to solve our recipe problem, and the gentler way happens to be the most useful thing bubbling gives us.

## One Listener for Many Buttons

Our card has two buttons right now, Like and Share. Imagine our card had twenty. Adding a separate listener to each button works, but it is tedious, and any button we add later with JavaScript won't have a listener unless we remember to add one:

[Diagram: two cards side by side. The left card has twenty small buttons, each with its own tiny blue ear icon, labeled "20 listeners". The right card has the same twenty buttons with no icons, and a single large blue ear on the card itself, labeled "1 listener". Alt: comparison of twenty buttons with twenty listeners versus a card with one listener.]

Because clicks on all of these buttons bubble up through our card, we can put a single listener on our card and let the clicks come to us:

[Diagram: our card with "h2", "button#like", and "button#share" inside it. Green arrows rise from both buttons and from the "h2" into one blue ear icon on "div.card". Alt: clicks from the heading and both buttons bubbling up into a single listener on the card.]

Inside that one listener, the `target` property on our event tells us which element was actually clicked. The `currentTarget` property tells us which element our listener is attached to...which is simply our card. Here is our card listener, with the `stopPropagation` call from earlier no longer needed:

```javascript
card.addEventListener("click", function (event) {
  let button = event.target.closest("button");

  if (button === null) {
    console.log("Opening the recipe...");
    return;
  }

  console.log(button.id, "was clicked inside", event.currentTarget.className);
});
```

We use `closest` because the target is the deepest element under our pointer. If our Like button had a heart icon inside it, clicking on the heart would make the heart icon the target. The `closest` method starts at the heart icon and walks up until it finds a button (or returns `null` if there isn't one):

[Diagram: a zoomed-in "button#like" containing a small heart icon labeled "event.target". A dashed purple arrow labeled "closest('button')" goes from the heart up to the button outline, which is highlighted. A separate label on the surrounding card reads "event.currentTarget". Alt: closest walking up from the clicked heart icon to the Like button, with the card marked as the current target.]

Try it out. Click on the Like button, the Share button, and the empty space around the heading. The two buttons log their ids, and clicking anywhere else on our card opens the recipe. Our page is behaving correctly, and there isn't a `stopPropagation` call anywhere in our code.

This approach, where a parent element listens on behalf of all of the children inside it, is called **event delegation**. You'll see event delegation all over the place in real-world code, especially for lists and tables whose rows change while the page is running.

## Wrapping Up

Alright, our click has finally finished the long trip, and so have we. When we click on something, the browser doesn't quietly hand the click to that one element. The event starts at `window`, travels down through all of the target's ancestors during the capturing phase, arrives at the target, and bubbles back up the same path to `window`. Our listeners run during bubbling unless we ask for capturing with `{ capture: true }`. We can end the trip early with `stopPropagation`, though we need to be careful about whose listeners we are cutting off.

The one part of all this that I still find a bit meh is that boolean third argument, since a lone `true` tells someone reading our code nothing about what the `true` does. I'd stick with the options object whenever you can.

The next time a listener on a parent element runs when you weren't expecting it, you'll know exactly which direction the event was heading. And if a teammate ever asks why their dropdown menu refuses to close, it might be worth searching their code for `stopPropagation` first!
