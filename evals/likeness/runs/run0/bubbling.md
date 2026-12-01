# Event capturing and bubbling in JavaScript

Here is a situation you may have run into. We have a list item with a Remove button inside it, and we attach a click listener to the button so that it removes the item. Later on, we attach a click listener to the list item itself so that clicking anywhere on the row highlights it. Then we click the Remove button, and both listeners run. The row lights up and disappears at the same time, which is not something anybody asked for:

[Levity: a small Remove button inside a list row, throwing its arms up and saying "I only wanted to remove the milk!" while the row around it flashes bright yellow. Alt: the Remove button is exasperated that the list row around it got highlighted when only the button was clicked.]

Nothing is broken here. The browser is doing exactly what it was designed to do, and it does it in a very specific order. In this tutorial, we'll follow one click from the moment it happens to the moment the browser is done with it. By the end, you'll be able to predict which listeners run and in what order, and you'll know how to step in when you don't like the answer.

Onwards!

## Our grocery list

To see what is going on, we need a small example we can poke at. What we are going to use is a grocery list with three items, where each item has its own Remove button:

```html
<!DOCTYPE html>
<html>
<head>
  <title>Grocery list</title>
</head>
<body>
  <ul id="groceryList">
    <li id="milkItem">
      Milk <button id="removeMilk">Remove</button>
    </li>
    <li>
      Eggs <button>Remove</button>
    </li>
    <li>
      Bread <button>Remove</button>
    </li>
  </ul>

  <script>
    // our code will go here
  </script>
</body>
</html>
```

The Milk item and its button have `id` values because we are going to be listening to them a lot. Eggs and Bread are mostly here to keep Milk company for now (they'll get their moment later).

When the browser reads this HTML, it doesn't keep it around as text. It turns it into a tree of objects (aka the DOM), where every element is a node and every node knows who its parent is. If we focus on just the path from the top of the page down to the Milk item's button, our tree looks like this:

[Diagram: a vertical chain of labeled boxes connected by lines, from top to bottom: window, document, html, body, ul#groceryList, li#milkItem, button#removeMilk. The Eggs and Bread li elements are drawn faded, branching off ul#groceryList as siblings of li#milkItem. The window box has a dashed border to show it isn't an element from our HTML. Alt: a tree with window at the top, followed by document, html, body, the grocery list, the Milk list item, and the Remove button at the bottom.]

Something in this tree may look a little out of place, and that is `window` sitting above `document`. It isn't part of our HTML at all, but as we'll see shortly, it is very much part of this story. The other detail to keep in mind is the nesting. The button lives inside `milkItem`, which lives inside `groceryList`, which lives inside `body`, and so on all the way up. Take a mental snapshot of this chain from `window` down to `removeMilk`, because the rest of this tutorial is about how a click travels along it.

## Who heard the click?

Let's recreate the problem from the beginning. We'll add a click listener to the Milk item's button and another click listener to the Milk item itself:

```javascript
let groceryList = document.querySelector("#groceryList");
let milkItem = document.querySelector("#milkItem");
let removeMilk = document.querySelector("#removeMilk");

removeMilk.addEventListener("click", function () {
  console.log("removeMilk heard the click!");
});

milkItem.addEventListener("click", function () {
  console.log("milkItem heard the click!");
});
```

Open this page in your browser, bring up the console in your developer tools, and click on the Remove button next to Milk. Here is what shows up in the console:

```
removeMilk heard the click!
milkItem heard the click!
```

Both listeners ran, and they ran in a particular order. The button heard the click first, and the list item heard it second. Now try clicking on the word Milk itself, away from the button. This time, only `milkItem heard the click!` shows up.

So, why does the list item hear a click that clearly happened on the button? The answer has to do with where the button is. If we draw our page as nested boxes instead of a tree, it's easier to see:

[Diagram: three nested rectangles. The outermost is labeled ul#groceryList, the middle one is labeled li#milkItem and contains the text "Milk", and the innermost is a button labeled "Remove". A mouse pointer sits on the Remove button. All three rectangles have a yellow outline to show that the pointer is inside each of them. Alt: nested boxes showing that a click on the Remove button is also inside the Milk list item and inside the grocery list.]

When our mouse pointer was over the button, it was also over the list item. It was also over the list, and over the body. In a very real sense, we clicked all of them at once. The browser knows this, so instead of telling only the button about the click, it gives every element along that chain a chance to hear about it.

That raises two questions. In what order does each element get its chance? And why did the button go before the list item in our example? To answer both, we need to look at the route the browser takes.

## The round trip

Whenever an event like a click happens, the browser first figures out which element is the deepest one under the pointer. In our case, that's the `removeMilk` button. This element is called the **target** of the event, because it's the element the event is ultimately aimed at.

What the browser does next is the part that surprises a lot of people. It doesn't start at the target. It starts at the very top, at `window`, and travels down the chain one ancestor at a time until it reaches the target. Once it gets there, it turns around and travels all the way back up to `window` again. At every stop along the way, in both directions, the browser checks whether that element has a listener for this event. If it does, the listener runs.

Here is what that round trip looks like for our click:

[Diagram: the same vertical chain from window down to button#removeMilk. A blue arrow runs down the left side of the chain from window to the button, labeled "trip down". The button box is filled orange. A green arrow runs up the right side of the chain from the button back to window, labeled "trip up". Alt: the click travels down the left side from window to the Remove button, then back up the right side from the button to window.]

Each part of this trip has a name. The trip down from `window` toward the target is called the **capturing phase**. The moment the event arrives at the target is called the **target phase**. The trip back up from the target to `window` is called the **bubbling phase**, because the event rises up through its ancestors like a bubble rising through a glass of water.

Every click you've ever made on a web page took this round trip, and so do most other events, like key presses and form submissions. Which listeners run, and in what order, depends on where each listener sits in the chain and which part of the trip it signed up for.

This brings us back to our little mystery. If the trip starts at the top, shouldn't `milkItem` have heard about the click before the button did?

## Why we only saw the trip up

As it turns out, `milkItem` did get a chance to hear the click on the way down. It just wasn't listening at that point. When we call `addEventListener` with two arguments like we did earlier, our listener only runs during the bubbling phase. It completely ignores the event as it passes by on the way down.

To listen on the way down instead, we pass in a third argument:

```javascript
milkItem.addEventListener("click", function () {
  console.log("milkItem heard the click on the way down!");
}, true);
```

That `true` tells the browser that we want this listener to run during the capturing phase. I'll admit that a bare `true` at the end of a function call is a bit meh when it comes to readability, so you can also pass in an options object that says the same thing:

```javascript
milkItem.addEventListener("click", function () {
  console.log("milkItem heard the click on the way down!");
}, { capture: true });
```

Both versions behave identically. If you leave the third argument out, or set it to `false`, you get the default bubbling behavior we saw earlier.

Replace our earlier `milkItem` listener with one of these capturing versions, and click the Remove button again. This time, the console shows something different:

```
milkItem heard the click on the way down!
removeMilk heard the click!
```

The list item now hears the click before the button does, even though the click happened on the button. This is usually the moment where event ordering starts to feel wrong, and that's a fair reaction:

[Levity: a parent labeled "li#milkItem" standing at a mailbox, reading a letter addressed to their kid, while the kid, labeled "button#removeMilk", stands nearby looking very annoyed. Alt: the Milk list item reads a letter addressed to the Remove button before the button gets to see it.]

What's happening is that `milkItem` sits above the button in our chain. During the capturing phase, the event passes through `milkItem` before it ever reaches the button. Because our listener on `milkItem` now listens on the way down, it runs first. This means that a capturing listener on an ancestor gets a look at the event before the target does, and before any bubbling listener anywhere in the chain.

## Watching every stop

So far we've been listening at one or two stops. To really see the round trip, let's listen at every stop along our chain, on the way down and on the way up. Below is some code that does exactly that (if you still have the listeners from the previous sections, remove them first so the console stays readable):

```javascript
let groceryList = document.querySelector("#groceryList");
let milkItem = document.querySelector("#milkItem");
let removeMilk = document.querySelector("#removeMilk");

let stops = [
  ["window", window],
  ["document", document],
  ["html", document.documentElement],
  ["body", document.body],
  ["groceryList", groceryList],
  ["milkItem", milkItem],
  ["removeMilk", removeMilk]
];

for (let [name, element] of stops) {
  element.addEventListener("click", function () {
    console.log(`capturing: ${name}`);
  }, true);

  element.addEventListener("click", function () {
    console.log(`bubbling: ${name}`);
  });
}
```

For each stop, we add two listeners. The first one passes `true` as the third argument, so it runs during the capturing phase. The second one leaves the third argument out, so it runs during the bubbling phase. Each listener logs which kind of listener it is and which element it is attached to.

Click the Remove button next to Milk. Your console will show fourteen lines:

```
capturing: window
capturing: document
capturing: html
capturing: body
capturing: groceryList
capturing: milkItem
capturing: removeMilk
bubbling: removeMilk
bubbling: milkItem
bubbling: groceryList
bubbling: body
bubbling: html
bubbling: document
bubbling: window
```

Let's walk through this output one piece at a time and match it against our tree.

### Step 1: The trip down

The first six lines are the capturing phase. The click starts at `window` and passes through `document`, `html`, `body`, `groceryList`, and `milkItem` in that order, and each capturing listener runs as the event passes by:

[Diagram: the vertical chain. The boxes from window down to li#milkItem are filled blue and numbered 1 through 6 on their left side. A blue downward arrow runs alongside them and stops just above button#removeMilk, which is still unfilled. Alt: the capturing phase visits window, document, html, body, the grocery list, and the Milk item in order, stopping just above the Remove button.]

None of the bubbling listeners have run yet. Our bubbling listeners only care about the trip up, so the browser skips them on the way down.

### Step 2: Arriving at the target

Lines 7 and 8 are the event arriving at `removeMilk`, our target:

[Diagram: the same chain. The six boxes from window to li#milkItem are now a faded blue to show they've already been visited. button#removeMilk is filled orange and labeled with the numbers 7 and 8. Alt: the event reaches the Remove button, where both of its listeners run.]

What's noteworthy here is that both of the button's listeners ran, including the one we registered for the capturing phase. The target is where the trip turns around, and the browser treats this moment as a phase of its own. Any listener on the target runs here, whether it asked for capturing or not. Our console labels say "capturing" and "bubbling" because that's how we added the two listeners, but the browser considers both of them to be running in the target phase.

In modern browsers, a capturing listener on the target runs before a bubbling one. Older browsers ran listeners on the target in whatever order they were added. In our code, we added the capturing listener first, so we get the same output either way.

### Step 3: The trip back up

The last six lines are the bubbling phase. The event leaves the button and climbs back up through `milkItem`, `groceryList`, `body`, `html`, `document`, and finally `window`:

[Diagram: the same chain. button#removeMilk is now a faded orange. The boxes from li#milkItem up to window are filled green and numbered 9 through 14 on their right side, with a green upward arrow running alongside them from the button to window. Alt: the bubbling phase visits the Milk item, the grocery list, body, html, document, and window in order on the way back up.]

Once the event makes it back to `window`, the trip is over. The bubbling order is the exact reverse of the capturing order. On the way up, the element closest to the target hears about the click first, and `window` hears about it last.

Try clicking on the word Eggs next. The trip is shorter this time. The target is the Eggs list item, so the event never goes anywhere near `milkItem` or `removeMilk`. You'll only see `window`, `document`, `html`, `body`, and `groceryList` in your console, once on the way down and once on the way up.

What we just did was follow a single click through every stop on its round trip and match each line of output to a spot on our tree. Pretty neat, right? Now that we know the route, it's time to look at the tools JavaScript gives us for learning about the trip while it's happening, and for stopping it partway through.

## Where did this event come from?

Every listener along the route receives the same event object. The browser doesn't make a new one at each stop. It passes the same object along and updates a few of its properties as it goes. Two of those properties answer the questions a listener most often wants to ask: which element was actually clicked, and which element is this listener attached to?

Let's add a listener to `groceryList` that prints them out (you may want to comment out the loop from the previous section so your console doesn't get too noisy):

```javascript
groceryList.addEventListener("click", function (event) {
  console.log(event.target.id);
  console.log(event.currentTarget.id);
  console.log(event.eventPhase);
});
```

Clicking the Remove button next to Milk prints this:

```
removeMilk
groceryList
3
```

The `event.target` property is the element where the event started, which is our button. It stays the same at every stop on the trip. The `event.currentTarget` property is the element whose listener is running right now, which is `groceryList`. It changes at every stop. If we had logged these two properties from all fourteen listeners in the previous section, `event.target` would have been `removeMilk` every single time, while `event.currentTarget` would have walked down our chain and back up again:

[Diagram: the vertical chain with the blue down arrow and green up arrow from earlier. A sticky note labeled "event.target = button#removeMilk" is pinned next to the button and never moves. A pointer labeled "event.currentTarget" is shown at li#milkItem on the green upward path, with faded copies of the same pointer at every other stop. Alt: event.target always points at the Remove button, while event.currentTarget points at whichever element's listener is running at that moment.]

The `eventPhase` property tells us which part of the trip we are in, as a number. A value of **1** means the capturing phase, **2** means the event is at the target, and **3** means the bubbling phase. Our `groceryList` listener printed **3** because we added it without a third argument, so it ran on the way up.

## Stopping the trip early

Sometimes we don't want an event to finish its trip. Remember our problem from the very beginning, where clicking the Remove button also highlighted the row? Let's go back to that version, with a button that removes its item and a list item that highlights itself (assuming we have a `highlighted` class in our CSS that gives the row a background color). One way to fix our problem is to have the button's listener stop the event from going any further:

```javascript
removeMilk.addEventListener("click", function (event) {
  event.stopPropagation();
  milkItem.remove();
});

milkItem.addEventListener("click", function () {
  milkItem.classList.toggle("highlighted");
});
```

The `stopPropagation` method tells the browser that this event shouldn't travel to any more elements. Our button's listener still runs to completion, and the Milk item gets removed. The event just never continues up to `milkItem`, so the highlight listener never runs. Clicking anywhere else on the Milk row still highlights it, because those clicks don't pass through the button at all.

Here is where the event stops in our chain:

[Diagram: the vertical chain. The blue capturing arrow runs down to button#removeMilk, which is filled orange with a small red stop sign next to it. The green bubbling arrow above the button is drawn faded with a red X over it, and the boxes from li#milkItem up to window are greyed out. Alt: calling stopPropagation at the Remove button prevents the click from bubbling up to the Milk item and to every element above it.]

The other detail to keep in mind, and this is a BIG detail, is that `stopPropagation` stops the trip wherever the event currently is. That includes the trip down. If a capturing listener on `groceryList` calls `stopPropagation`, the event never reaches `milkItem` or any of the buttons:

```javascript
groceryList.addEventListener("click", function (event) {
  event.stopPropagation();
}, true);
```

With this one listener in place, none of our Remove buttons work anymore. That is a rough thing to debug when you didn't write the listener yourself, so be careful about stopping events during the capturing phase.

There's also a stronger version called `stopImmediatePropagation`. When we call `stopPropagation`, any other listeners attached to the same element still run, and only the elements further along the trip get skipped. When we call `stopImmediatePropagation`, the remaining listeners on the current element get skipped as well.

One more thing trips people up here. The `stopPropagation` method has nothing to do with `preventDefault`. The `preventDefault` method stops the browser's built-in behavior for an event, like following a link or submitting a form, and it doesn't change the event's trip at all. Calling one doesn't call the other.

I'm not a big fan of reaching for `stopPropagation` as the first fix. A lot of code relies on hearing events as they bubble up to `document`. A dropdown menu that closes when you click anywhere outside of it is usually a click listener on `document`, and plenty of analytics scripts work the same way. If we stop a click from bubbling, all of that code stops hearing about it, and the bug report we get will say something like "the menu doesn't close when I click Remove" (good luck connecting those dots). A gentler fix is to have the list item's listener check `event.target` and ignore clicks that started on a button. That idea of checking `event.target` from an ancestor leads us right into the next section.

## Putting bubbling to work

So far, bubbling has mostly been something that surprises us. As it turns out, it's also one of the most useful behaviors the browser gives us.

Right now, every Remove button in our grocery list needs its own listener. With three items, that's three listeners. With 300 items, that's 300 listeners. If we add a new item to the list later, we also have to remember to attach a listener to its button, or that button won't do anything when clicked.

Since every click on a Remove button bubbles up through `groceryList`, what if we listened there instead? A single listener on the list could handle clicks for every button inside it:

```javascript
let groceryList = document.querySelector("#groceryList");

groceryList.addEventListener("click", function (event) {
  let button = event.target.closest("button");

  if (button === null) {
    return;
  }

  button.closest("li").remove();
});
```

When a click bubbles up to `groceryList`, we use `event.target` to find out where the click actually started. The `closest` method starts at that element and walks up through its ancestors, returning the first element that matches the selector we give it (including the starting element itself). If the click started on a button, or on something inside a button like an icon, we get that button back. If the click started somewhere else, like on the word Eggs, we get `null` and return early. Once we have our button, we find the list item it belongs to and remove it.

Here is how our setup changes when we replace the per-button listeners with a single listener on the list:

[Diagram: two panels side by side. The left panel, labeled "Before", shows the three grocery rows with a small ear icon on each Remove button to represent three separate listeners. The right panel, labeled "After", shows the same three rows with no icons on the buttons, a single ear icon on the border of ul#groceryList, and three green arrows rising from the buttons up to that one icon. Alt: before, each Remove button has its own listener; after, clicks from all three buttons bubble up to one listener on the list.]

Try it out by clicking any Remove button. Notice that its item disappears from the list. Clicking on the text of an item does nothing at all. Now let's add a brand new item from the console:

```javascript
let newItem = document.createElement("li");
newItem.innerHTML = "Cheese <button>Remove</button>";
groceryList.append(newItem);
```

Click the Remove button next to Cheese. It works, even though that button didn't exist when we added our listener. Our listener lives on `groceryList`, and any button that ends up inside `groceryList` will have its clicks bubble up there.

Handing the job of handling many children's events to one shared ancestor has a name, and it's called **event delegation**. It's the reason bubbling is worth understanding even if you never write a capturing listener in your life. Tables with hundreds of rows, menus, chat windows that keep adding messages, and to-do lists like ours all lean on it.

## Events that only make half the trip

Before we wrap up, there is one more wrinkle. Not every event bubbles. A handful of events skip the trip back up entirely, and the ones you're most likely to run into are `focus`, `blur`, `mouseenter`, and `mouseleave` (their cousins `mouseover` and `mouseout` do bubble, which is a common source of confusion). If we put a regular `focus` listener on `groceryList`, it won't hear anything when one of the Remove buttons gets focus, like when we tab to it with the keyboard.

What's interesting is that these events still make the trip down. Capturing happens for every event, whether it bubbles or not. For a non-bubbling event like `focus`, the round trip from earlier is really only half a trip:

[Diagram: the vertical chain from window to button#removeMilk. The blue capturing arrow runs down the left side to the button, which is filled orange and shows a keyboard focus ring. On the right side, where the green upward arrow used to be, there is a dotted outline of an arrow with the label "no bubbling for focus". Alt: a focus event travels down to the Remove button during the capturing phase but never travels back up.]

This means that if we really want our list to hear about focus changes inside it, we can listen during the capturing phase:

```javascript
groceryList.addEventListener("focus", function (event) {
  console.log(`${event.target.textContent} got focus`);
}, true);
```

Press Tab a few times to move between the Remove buttons. Each time a button gets focus, our listener on `groceryList` logs it, even though `focus` never bubbles.

There are also bubbling versions of the focus events, called `focusin` and `focusout`, that were made for exactly this situation. If you're ever unsure whether an event bubbles, check its `bubbles` property inside any listener. It's either `true` or `false`, and it'll tell you right away.

## Conclusion

When we started, a click on a Remove button also highlighted the row it was in, and it felt like the browser was misbehaving. What was really happening is that every click takes a round trip through the page. It starts at `window`, travels down through every ancestor of the element we clicked, arrives at that element, and then climbs all the way back up to `window`. The trip down is the capturing phase, the stop at the element is the target phase, and the trip up is the bubbling phase.

Our listeners run during the bubbling phase by default, and that's why the button heard the click before its list item did. Passing `true` (or `{ capture: true }`) as the third argument to `addEventListener` lets a listener hear the event on the way down instead. Along the way, `event.target` stays pointed at the element where the event started, while `event.currentTarget` follows the event from stop to stop. When we call `stopPropagation`, the trip ends wherever the event happens to be at that moment. Event delegation works because clicks bubble up to an ancestor that is already listening for them.

The events we looked at here all came from the browser. When we create our own events using `CustomEvent`, they don't bubble at all unless we explicitly ask them to, and that is something we will explore in a future tutorial!
