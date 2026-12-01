# Closures in JavaScript

Here is something that sounds like it shouldn't work. We call a function, and that function creates a variable. The function finishes running. Normally, that's the end of the variable, and nothing can ever get to it again. Except, in JavaScript, a variable can sometimes keep going long after the function that created it has finished, and a completely different function can still read it and change it:

[Levity: A cartoon box labeled "function" walking out of a room with its coat on, while a small tag labeled "count = 3" stays behind on a chair, cheerfully waving goodbye. Alt: a function leaves the room while one of its variables stays behind and waves.]

As it turns out, this is on purpose, and a lot of everyday JavaScript (event handlers and timers especially) depends on it. In this tutorial, we'll figure out how a variable can outlive the function that made it, why we'd ever want that, and where it can trip us up.

Onwards!

## Where variables live

Before we get to the weird part, let's make sure we're on the same page about where variables live. When we declare a variable inside a function, that variable belongs to the function. Code outside the function can't see it:

```javascript
function jump() {
  let height = 10;
  console.log("Pip jumped " + height + " cm");
}

jump();              // Pip jumped 10 cm
console.log(height); // ReferenceError: height is not defined
```

Every time we call `jump`, JavaScript creates a brand new `height` variable. When the call finishes, that `height` is no longer needed, and JavaScript cleans it up. To be a bit more precise, JavaScript cleans up a variable once nothing in our program can reach it anymore. Take a mental note of that "once nothing can reach it" part, because we'll come back to it shortly.

The other half of the story is what happens when we put a function inside another function. The inner function can see the variables of the function it lives in:

```javascript
function jump() {
  let height = 10;

  function describe() {
    console.log("Pip jumped " + height + " cm");
  }

  describe();
}

jump(); // Pip jumped 10 cm
```

The `describe` function doesn't declare a `height` variable of its own. When it asks for `height`, JavaScript looks inside `describe` first, doesn't find it, and then looks in the surrounding function, which is `jump`. That's where it finds it.

If we draw our code as boxes inside of boxes, it looks as follows:

[Diagram: Two nested rectangles. The outer rectangle is labeled "jump" and contains a variable tag "height = 10". Inside it is a smaller rectangle labeled "describe". A green arrow goes from inside "describe" outward to the "height" tag, marked with a check. A red arrow from outside the "jump" rectangle tries to point inward at "height" and is blocked with an X. Alt: an inner function can reach outward to its parent's variable, but code outside the parent cannot reach in.]

Look at the two arrows. The `describe` function can reach out to `jump`'s variables, but nothing outside `jump` can reach in. What decides this is where we wrote the function in our code. It has nothing to do with where or when the function gets called. This rule has a name, and it's called **lexical scope** ("lexical" is a fancy way of saying "based on where the text sits").

## Counting Pip's jumps

Let's give ourselves a real problem to solve. We have a frog named Pip, and every time Pip jumps, we want to keep a running count of how many jumps Pip has made. Right now, Pip has made zero jumps. After one jump, we want to see 1. After another jump, we want to see 2, and so on.

### Attempt 1: A variable inside the function

The most obvious first try is to put a counter inside our `jump` function:

```javascript
function jump() {
  let jumpCount = 0;
  jumpCount++;
  console.log("Pip jump #" + jumpCount);
}

jump(); // Pip jump #1
jump(); // Pip jump #1
jump(); // Pip jump #1
```

Pip is stuck on jump #1 forever. Do you know why? Each call to `jump` creates a brand new `jumpCount` that starts at 0, bumps it up to 1, prints it, and then throws it away when the call ends. The next call has no idea the previous one ever happened:

[Diagram: Three separate boxes side by side, each labeled "jump() call" with a number 1, 2, or 3 above it. Each box contains its own tag "jumpCount = 1". Below each box, a small trash can shows the box being discarded after the call. Alt: every call to jump gets its own fresh counter, which is thrown away when the call ends.]

### Attempt 2: A global variable

OK, so let's move the counter outside the function where it won't get reset:

```javascript
let jumpCount = 0;

function jump() {
  jumpCount++;
  console.log("Pip jump #" + jumpCount);
}

jump(); // Pip jump #1
jump(); // Pip jump #2
jump(); // Pip jump #3
```

This works! The count survives between calls because it lives outside of `jump` and never goes away. The problem is that it lives out in the open where everything can see it:

[Diagram: A large rectangle labeled "global scope" containing a tag "jumpCount = 3" sitting in the middle. A box labeled "jump" has a green arrow pointing at the tag. Two other boxes, labeled "some other script" and "a typo somewhere", also have orange arrows pointing at the tag, one with a speech bubble saying "jumpCount = -500". Alt: a global counter can be changed by any code on the page, not just the jump function.]

Any code on our page can read or overwrite `jumpCount`. A line like `jumpCount = -500` in some other file would break Pip's count without any warning, and we'd have a fun afternoon tracking that down. This approach also gets messy the moment we add a second frog. If Lulu shows up, we need a `luluJumpCount` variable and a `luluJump` function that is a copy of `jump` with one name changed. A third frog means a third copy.

### What we actually want

Let's pull the good parts out of both attempts. We want a counter that:

1. Survives between calls to `jump`, like the global version does.
2. Can only be read or changed by `jump`, like the local version.
3. Can be created fresh for each frog, without copying and pasting code.

Before reading on, think about how you might pull this off using only functions and variables. The local version gets us privacy, and the global version gets us a counter that sticks around. What if there were a way to get both?

## A function that makes a function

This is where the "boxes inside of boxes" idea from earlier comes back. We are going to write a function whose whole job is to create a counter variable, create a `jump` function next to it, and hand that `jump` function back to us:

```javascript
function makeJumpCounter(name) {
  let jumpCount = 0;

  function jump() {
    jumpCount++;
    console.log(name + " jump #" + jumpCount);
  }

  return jump;
}

let pipJump = makeJumpCounter("Pip");

pipJump(); // Pip jump #1
pipJump(); // Pip jump #2
pipJump(); // Pip jump #3
```

Notice that the last line of `makeJumpCounter` is `return jump`, and there are no parentheses after `jump`. We aren't calling the inner function there. We are returning the function itself, the same way we might return a number or a string. In JavaScript, functions are values, so we can store them in variables and pass them around like anything else.

Pip's count now goes up the way we want. But how? The function that created `jumpCount` finished running before we ever called `pipJump`. Let's walk through it one step at a time.

### Step 1: Calling makeJumpCounter

When we call `makeJumpCounter("Pip")`, JavaScript creates the variables for this particular call. That gives us a `name` variable set to `"Pip"` and a `jumpCount` variable set to `0`:

[Diagram: A rectangle labeled "makeJumpCounter call" containing two tags, "name = 'Pip'" and "jumpCount = 0". Nothing else is in the scene yet. Alt: calling makeJumpCounter creates a name variable and a jumpCount variable starting at zero.]

### Step 2: Creating the inner jump function

Still inside that same call, JavaScript creates the `jump` function. Because of lexical scope, `jump` can see the `name` and `jumpCount` variables sitting right next to it. What's noteworthy is that `jump` doesn't just see them while it happens to be running. When a function is created, it keeps a link to the variables in the place where it was created, and it holds on to that link for as long as the function exists:

[Diagram: The same rectangle as before, labeled "makeJumpCounter call", with the same two tags "name = 'Pip'" and "jumpCount = 0". A new small box labeled "jump" now sits inside the rectangle, with a blue line connecting it to both tags. Alt: the new jump function is created with a link to the name and jumpCount variables beside it.]

### Step 3: makeJumpCounter finishes

Our `makeJumpCounter` function returns `jump`, and we store it in a variable called `pipJump`. At this moment, `makeJumpCounter` is done. Remember the mental note from earlier? JavaScript cleans up a variable once nothing can reach it anymore. Our `pipJump` variable points to the `jump` function, and the `jump` function has a link to `name` and `jumpCount`. Something can still reach them, so they stay:

[Diagram: The same scene as before, but the "makeJumpCounter call" rectangle is now drawn with a dashed, faded outline and a small "finished" label. The two tags "name = 'Pip'" and "jumpCount = 0" are still solid. A new tag outside the rectangle, labeled "pipJump", has an arrow pointing to the "jump" box, and the blue line from "jump" still connects to both variable tags. Alt: after makeJumpCounter finishes, its variables survive because pipJump points to jump, and jump still links to them.]

### Step 4: Calling pipJump

Now we call `pipJump()`. That runs the `jump` function, which asks for `jumpCount`. It doesn't have its own `jumpCount`, so JavaScript follows its link to the variables from Step 1 and finds the `jumpCount` that is currently `0`. It bumps it to `1` and prints `Pip jump #1`. When we call `pipJump()` again, it follows the same link to the same variable, which is now `1`, and bumps it to `2`. After the third call, here is where things stand:

[Diagram: The same scene as Step 3, with the faded "makeJumpCounter call" outline, the "pipJump" arrow, and the blue links. The only change is the tag, which now reads "jumpCount = 3" and is highlighted in yellow. Alt: after three calls to pipJump, the same jumpCount variable has climbed to 3.]

### Putting a name on it

What we just walked through is a function that keeps a live link to the variables that were around when it was created, and it keeps that link even after the outer function has finished running. That combination of a function plus the variables it remembers from the place it was created has a name, and it's called a **closure**. Our `pipJump` function, together with its link to `name` and `jumpCount`, is a closure.

> **Note: Isn't every function a closure, then?**
> Technically, yes. Every function in JavaScript keeps a link to the variables around where it was created, including functions declared at the top level of a file. In everyday conversation, though, people say "closure" when an inner function sticks around after its outer function has finished, like `pipJump` does. That's the case where the behavior is surprising and useful.

Let's check our closure against the list from earlier. The count survives between calls, so that's one. For the second item, there's a difference between what we can see and what our code can see. In our diagrams, we can see `jumpCount` sitting right there. That bird's-eye view is a luxury only we have. Code outside of `makeJumpCounter` has no name it can type to get to `jumpCount`. The only way in is to call `pipJump`, and `pipJump` only ever adds one.

Give this a try. Open a fresh browser tab, paste `makeJumpCounter` and the lines below it into the developer console, and call `pipJump()` a few times. You'll see Pip's count climb. Then type `jumpCount` by itself and press Enter. You'll get a `ReferenceError`, because from out here, that variable doesn't exist.

## One counter per frog

That leaves the third item on our list, which is making a separate counter for each frog. Because `makeJumpCounter` creates brand new variables every time we call it, we just call it once per frog (if you're following along in the console, refresh the page first so `pipJump` starts over):

```javascript
let pipJump = makeJumpCounter("Pip");
let luluJump = makeJumpCounter("Lulu");

pipJump();  // Pip jump #1
pipJump();  // Pip jump #2
luluJump(); // Lulu jump #1
pipJump();  // Pip jump #3
luluJump(); // Lulu jump #2
```

Pip and Lulu each have their own count, and calling one has no effect on the other. Here is what that looks like:

[Diagram: Two copies of the Step 4 scene placed side by side. On the left, a "pipJump" tag points to a "jump" box linked to "name = 'Pip'" and "jumpCount = 3". On the right, a "luluJump" tag points to a separate "jump" box linked to "name = 'Lulu'" and "jumpCount = 2". The two scenes share nothing. Alt: each call to makeJumpCounter produces its own function with its own private name and jumpCount.]

Each call to `makeJumpCounter` ran separately, so each one created its own `name` and its own `jumpCount`. The `jump` function created during Pip's call links to Pip's variables. The `jump` function created during Lulu's call links to Lulu's variables. We wrote the counting logic once, and we can stamp out as many frogs as we want.

If it helps, here is another way to picture a closure. Every function carries a little backpack. When the function is created, JavaScript puts the surrounding variables into the backpack, and the function takes that backpack everywhere it goes:

[Diagram: Two cartoon function characters labeled "pipJump" and "luluJump", each wearing a backpack. Pip's backpack has tags "name = 'Pip'" and "jumpCount = 3" poking out of it. Lulu's backpack has "name = 'Lulu'" and "jumpCount = 2". Alt: each function carries its own backpack of remembered variables.]

There's one detail about this backpack picture that we need to get right, and it's a HUGE detail. The backpack holds the actual variables. It doesn't hold photos of what the variables looked like when the function was created. Let's see why that matters.

## The backpack holds the real variables

Our frog code only has one function looking at `jumpCount`. What happens if we create several functions during the same call? Here is a `makeFrog` function that hands back three functions inside an object:

```javascript
function makeFrog(name) {
  let jumpCount = 0;

  return {
    jump: function () {
      jumpCount++;
    },
    reset: function () {
      jumpCount = 0;
    },
    getCount: function () {
      return name + " has made " + jumpCount + " jumps";
    }
  };
}

let pip = makeFrog("Pip");

pip.jump();
pip.jump();
console.log(pip.getCount()); // Pip has made 2 jumps

pip.reset();
console.log(pip.getCount()); // Pip has made 0 jumps
```

All three functions were created during the same call to `makeFrog`, so all three link to the very same `jumpCount` variable:

[Diagram: A faded, dashed rectangle labeled "makeFrog('Pip') call" containing a single tag "jumpCount = 0". Three small boxes labeled "jump", "reset", and "getCount" sit around it, each with a blue line to that one tag. A "pip" object tag outside groups the three boxes. Alt: three functions created in the same call share a single jumpCount variable.]

When `jump` changes `jumpCount`, `getCount` sees the change. When `reset` sets it back to `0`, both of the others see that too. If each function had its own snapshot of `jumpCount` from the moment it was created, `getCount` would report `0` no matter how many times Pip jumped, and `reset` would be resetting a copy nobody else looks at.

This pattern is how JavaScript developers made private data for a very long time. The only way to touch `jumpCount` is through the three functions we chose to hand out. (Classes now have `#private` fields that do something similar, but closures were doing this job long before those showed up.)

## The loop that counts to four, three times

That live link to the real variables can also confuse us, and there's one very famous situation where it does. Let's say Pip is hopping across three lily pads, and we want to announce each landing one second later. Here is a reasonable-looking way to write that:

```javascript
for (var i = 1; i <= 3; i++) {
  setTimeout(function () {
    console.log("Pip lands on lily pad " + i);
  }, 1000);
}
```

We'd expect to see lily pads 1, 2, and 3. What we actually see after one second is this:

```text
Pip lands on lily pad 4
Pip lands on lily pad 4
Pip lands on lily pad 4
```

There is no lily pad 4. Pip has landed on a lily pad that doesn't exist, three separate times:

[Levity: Pip the frog, mid-air, looking down in confusion at an empty patch of water with a sign floating in it that reads "Lily pad 4", while three real lily pads numbered 1, 2, and 3 sit unused behind him. Alt: a confused frog about to land on a lily pad that doesn't exist, while the three real ones are ignored.]

So what happened? A variable declared with `var` belongs to the whole surrounding function (or to the global scope, if there is no function), and it doesn't get a fresh copy each time around the loop. This means there is exactly one `i` in this code. Each of our three callback functions is a closure, and all three of them link to that one `i`:

[Diagram: A single tag "i = 4" in the center. Three small boxes labeled "callback 1", "callback 2", and "callback 3" each have a blue line to that one tag. A clock icon off to the side shows "1 second later". Alt: all three timer callbacks link to the same single i variable, which is 4 by the time they run.]

The loop itself runs almost instantly. It sets `i` to 1, schedules a callback, bumps `i` to 2, schedules another, bumps `i` to 3, schedules a third, and then bumps `i` to 4. At that point, `i <= 3` is false, so the loop stops. A full second later, the callbacks finally run. Each one follows its link to `i` and finds the value that's there right now, which is 4. This is the same live-variable behavior that made `reset` work in the previous section, and here it's working against us.

The fix is to swap `var` for `let`:

```javascript
for (let i = 1; i <= 3; i++) {
  setTimeout(function () {
    console.log("Pip lands on lily pad " + i);
  }, 1000);
}
```

Now we get lily pads 1, 2, and 3. When a `for` loop declares its variable with `let`, JavaScript creates a separate `i` for each trip around the loop. Each callback is created during a different trip, so each one links to a different `i`:

[Diagram: The same layout as the previous diagram, but now there are three separate tags, "i = 1", "i = 2", and "i = 3". "callback 1" links only to "i = 1", "callback 2" to "i = 2", and "callback 3" to "i = 3". Alt: with let, each callback links to its own i from its own trip through the loop.]

I'll be honest, the `var` behavior here is a bit meh. It's one of the reasons modern JavaScript reaches for `let` and `const` almost everywhere. Before `let` existed, people worked around this by wrapping the loop body in an extra function call so each callback got its own variable, which worked but was a lot of ceremony for a three-line loop.

## Closures we've been using all along

Once you know what a closure looks like, you start seeing them everywhere. A very common one is an event handler. Let's say our page has a button for making Pip jump:

```javascript
function setUpJumpButton(name) {
  let jumpCount = 0;
  let button = document.querySelector("#jumpButton");

  button.addEventListener("click", function () {
    jumpCount++;
    button.textContent = name + " jumps: " + jumpCount;
  });
}

setUpJumpButton("Pip");
```

The `setUpJumpButton` function runs once when the page loads, and it finishes right away. The click handler runs much later, whenever somebody clicks the button. By then, `setUpJumpButton` is long done, but the handler still reaches `name`, `jumpCount`, and `button` through its link. It's the same setup as `pipJump`, with the browser holding on to the function instead of a variable we created.

Timers work the same way, which is what we just saw with the lily pads. Any time we pass a function to `setTimeout`, `setInterval`, or `addEventListener`, and that function uses a variable from around it, we're relying on a closure. If you've used React, every event handler you write inside a component is a closure over the props and state from that particular render, so when one of those handlers shows an old value, the question to ask is the same one we keep asking here: which variables did this function link to when it was created?

## What closures cost

There's one more consequence of that "once nothing can reach it" rule. A variable a closure links to sticks around for as long as the closure itself can be reached. Most of the time, that's exactly what we want, since it's the reason `pipJump` works. It can bite us when a closure lives a long time and happens to link to something large:

```javascript
function setUpButton() {
  let hugeList = new Array(1000000).fill("lily pad");
  let button = document.querySelector("#jumpButton");

  button.addEventListener("click", function () {
    console.log("There are " + hugeList.length + " lily pads");
  });
}
```

As long as that button is on the page and the click listener is attached, the handler can be reached. Because the handler uses `hugeList`, all million entries stay in memory too, even if we only ever needed the length. In a case like this, we can store just the length in its own variable and set `hugeList` to `null` once we have it, or we can remove the listener with `removeEventListener` when we're done with it. Closures are still something we'll use all the time. When a function is going to live a long time, though, it's worth a quick look at what it's holding on to.

## Wrapping up

We started with something that sounded like it shouldn't work, which was a variable that kept going after the function that created it had finished. What we found is that when we create a function inside another function, the inner function keeps a link to the variables around it. As long as something can still reach that inner function, JavaScript can't clean up those variables, so they stay alive. That function-plus-remembered-variables combo is a closure, and it gave Pip a counter that survives between calls, can't be messed with from the outside, and can be created fresh for every frog we add.

The same live link that makes closures useful is also behind the parts that surprise people. Every closure created in the same call shares the same variables, which is great for `reset` and not so great for a `var` loop full of timers. Closures also hold on to everything they link to, so a long-lived event handler can keep more in memory than we meant it to. Whenever a closure surprises you, it helps to draw it out. Sketch which call created which variables, and which functions link to them. Once that's on paper, what the closure does usually stops being a mystery.

There is one closely related idea we didn't touch here, which is the module pattern, where an entire chunk of an app is wrapped in a function so that only a few chosen functions get out. It's closures at a larger scale, and that is something we will look at in a future tutorial! For now, Pip is sitting at three jumps and counting.
