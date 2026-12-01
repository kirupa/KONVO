# Closures in JavaScript

If you have been writing JavaScript for a little while, you probably have a pretty good picture of how functions work. We call a function, the code inside our function runs, and any variables we declared inside it get created. When the function is done, those variables go away, and the next call starts over from scratch.

That picture is mostly right. The "mostly" is where things get interesting, because there are times when a function finishes running and some of its variables stick around anyway, like a houseguest who said goodbye twenty minutes ago and is still standing in the doorway:

[Levity: A cartoon function drawn as a box with little legs, wearing a coat and waving goodbye at an open front door. Behind the function, a small tag labeled "count = 0" is still sitting on the couch with a bowl of popcorn, clearly not going anywhere. Alt: a function says goodbye and walks out the door, but one of its variables stays put on the couch.]

In this article, we are going to look at why that happens and how we can use it on purpose in our own code.

Onwards!

## Functions Have Short Memories

We are going to start with a function that does something very simple. Our function is called `increment`, and its job is to add 1 to a number and print the result:

```javascript
function increment() {
  let count = 0;
  count = count + 1;
  console.log(count);
}

increment(); // 1
increment(); // 1
increment(); // 1
```

If we call `increment` three times, we might expect to see 1, 2, and 3. What we actually see is the number **1** printed three times in a row. Our `count` variable never gets past 1, no matter how many times we call our function.

To see why, we need to look at what JavaScript does behind the scenes when our function runs. Each time we call a function, JavaScript creates a fresh storage area (think of it as a little box) that holds all of the variables declared inside that function. Here is what the box for our first call to `increment` looks like:

[Diagram: A rounded box labeled "increment() - call #1". Inside the box, a tag reads "count" with the value 0 crossed out and replaced by a bold 1. To the right of the box, a small console panel shows "1". Alt: the first call to increment creates a box where count goes from 0 to 1, and 1 is printed to the console.]

Once our function finishes running, nothing in our code can reach that box anymore. JavaScript notices this and throws the box away, which frees up the memory the box was using (this cleanup is known as **garbage collection**). The second time we call `increment`, JavaScript builds a brand new box with `count` starting back at 0:

[Diagram: The same box style as before, now with two boxes side by side. The left box, "increment() - call #1", is faded, has a dashed outline, and has a small trash can icon next to it. The right box, "increment() - call #2", is solid, and its count tag again goes from 0 (crossed out) to 1. Alt: the first call's box has been thrown away, and the second call gets a new box where count once again goes from 0 to 1.]

Our `increment` function is basically living in Groundhog Day. Each time our function wakes up, `count` is 0 again. For a lot of functions, this is exactly the behavior we want. For a counter, it's not very helpful.

## Functions Inside Functions

Before we fix our counter, there is one more piece of the puzzle we need. In JavaScript, we can declare a function inside another function. When we do that, the inner function can read and change the variables that belong to the outer function:

```javascript
function outer() {
  let message = "Hello!";

  function inner() {
    console.log(message);
  }

  inner();
}

outer(); // Hello!
```

Our `inner` function doesn't have a variable called `message` of its own, yet `console.log(message)` happily prints "Hello!" anyway. When `inner` runs and asks for `message`, JavaScript first looks inside the box for `inner`. When JavaScript doesn't find `message` there, it moves outward and looks in the box for `outer`, which is where our `message` variable lives:

[Diagram: Two nested rounded boxes. The outer box is labeled "outer()" and contains a tag reading "message = 'Hello!'". Inside the outer box sits a smaller box labeled "inner()" that holds only the line "console.log(message)". Arrow 1 points around the inside of the inner box and ends at a small "not here" mark. Arrow 2 leaves the inner box and lands on the message tag in the outer box, which gets a green check mark. Alt: when inner looks for message, it checks its own box first and finds message in the outer box on the second try.]

Can this search go the other way, from an outer function into an inner one? Nope. An inner function can look outward at the boxes surrounding it, but an outer function can't look inward:

[Diagram: The same two nested boxes as the previous diagram. This time a tag reading "secret = 42" sits inside the inner() box, and an arrow starting in the outer() box tries to reach it but stops at the inner box's edge with a red X. Alt: outer cannot reach a variable declared inside inner, because lookups only travel outward.]

Our `outer` function has no way of reading a variable declared inside `inner`. Because this lookup is decided by where we wrote our functions in our code, this behavior is known as **lexical scope** ("lexical" is a fancy way of saying "based on where the code is written").

## Returning the Inner Function

Now we are going to combine the two ideas. Instead of calling our inner function right away, we are going to return it from the outer function and call it later. Here is our updated counter:

```javascript
function makeCounter() {
  let count = 0;

  function increment() {
    count = count + 1;
    console.log(count);
  }

  return increment;
}

let counter = makeCounter();

counter(); // 1
counter(); // 2
counter(); // 3
```

This time, calling `counter` three times gives us **1**, **2**, and **3**. That is the behavior we wanted from the very beginning, but something weird is going on here. Our `count` variable lives inside `makeCounter`, and `makeCounter` finished running before we ever called `counter`. By the rules we saw earlier, the box holding `count` should have been thrown away by now. How is our counter still counting?

Our houseguest from earlier has made himself at home:

[Levity: The same "count" tag from the opening gag, now stretched out on the couch surrounded by three empty popcorn bowls labeled 1, 2, and 3. Outside the closed front door, the function box, now labeled "makeCounter()", stands on the porch looking confused. Alt: the count variable is still living in the house even though makeCounter left a while ago.]

To figure out what is happening, we will walk through our code one step at a time.

### Step 1: Calling makeCounter

When we call `makeCounter`, JavaScript creates a new box for it, just like we saw before. Inside this box, our `count` variable gets created with a value of **0**:

[Diagram: A single rounded box labeled "makeCounter() box". Inside, a tag reads "count = 0". Off to the left, the line "let counter = makeCounter();" has an arrow pointing at the box. Alt: calling makeCounter creates a box that holds count with a value of 0.]

### Step 2: Creating the increment Function

Next, our `increment` function gets created inside this box. When JavaScript creates a function, it also gives that function a hidden link back to the box the function was created in. This means our `increment` function now has a link to the box holding `count`:

[Diagram: The same "makeCounter() box" with "count = 0" inside. A new function shape labeled "increment" now sits inside the box, with a thick orange arrow running from increment back to the edge of the makeCounter box. Alt: the increment function is created inside the makeCounter box and keeps a link pointing back to that box.]

### Step 3: Returning from makeCounter

Our `makeCounter` function returns `increment` and finishes running. The `increment` function gets stored in our `counter` variable, which lives outside of `makeCounter`. Normally, this is when the box for `makeCounter` would get thrown away. This time, JavaScript can't throw the box away, because our `counter` variable points to `increment` and `increment` still has its link to the box:

[Diagram: A "counter" variable tag on the far left with an arrow to the "increment" function shape, which now sits outside the box. The orange arrow still runs from increment to the "makeCounter() box", which still contains "count = 0". The box's label has a small note reading "makeCounter() finished", and there is no trash can anywhere. Alt: even though makeCounter has finished, its box survives because counter points to increment and increment points to the box.]

### Step 4: Calling counter

When we call `counter()` for the first time, our `increment` function runs and asks for `count`. JavaScript looks in the box for this call of `increment` first and doesn't find `count` there. Following the hidden link, JavaScript moves outward to the `makeCounter` box, finds `count`, and changes its value from 0 to **1**:

[Diagram: Same scene as step 3. A small temporary box labeled "increment() call" appears next to the increment function with a "not here" mark inside. An arrow follows the orange link into the makeCounter box, where the count tag changes from 0 (crossed out) to 1. A console panel at the bottom shows "1". Alt: the first call to counter follows the link into the saved box and changes count from 0 to 1.]

### Step 5: Calling counter Again

The second time we call `counter()`, the exact same thing happens. Our `increment` function follows its link to the very same box, where `count` is still sitting at 1 from last time. Our count goes up to **2**, and on the third call, our count goes up to **3**:

[Diagram: The saved makeCounter box shown three times in a row like frames of film, with the count tag reading 1, 2, and 3. The console panel underneath shows 1, 2, and 3 printed in order. The orange link from increment points into each frame. Alt: each call to counter updates the same saved count variable, which goes from 1 to 2 to 3.]

The box never gets thrown away while our `counter` variable is around, so our count keeps going up.

What we just walked through is the whole mechanism this article is about. Our `increment` function, together with the box of variables it kept a link to, is known as a **closure**. The function "closes over" the variables around it (which is where the name comes from) and keeps them alive for as long as the function itself is around. Put more simply, a closure is a function that remembers the variables from the place where it was created, even when it runs somewhere else much later.

> **Note: Every Function Is a Closure**
> Technically, all functions in JavaScript keep a link to the scope they were created in, so all of them are closures. Most of the time we don't notice, because the outer box is still around anyway. When people say "closure," they usually mean an inner function that outlives its outer function, like our `counter` example.

## Each Call Builds a New Box

Something we haven't tried yet is calling `makeCounter` more than once. Let's create two counters and call them in a mixed-up order:

```javascript
let counterA = makeCounter();
let counterB = makeCounter();

counterA(); // 1
counterA(); // 2
counterB(); // 1
counterA(); // 3
```

Our `counterB` starts at 1, even though `counterA` has already counted up to 2. Each time we call `makeCounter`, JavaScript creates a brand new box with its own `count` variable, and the `increment` function created during that call links to that new box:

[Diagram: Two separate "makeCounter() box" shapes stacked vertically. The top box holds "count = 3" and has an orange link from an increment function stored in "counterA". The bottom box holds "count = 1" and has an orange link from a different increment function stored in "counterB". The two boxes are not connected in any way. Alt: counterA and counterB each have their own saved box, one holding a count of 3 and the other holding a count of 1.]

This means our two counters are completely independent of each other. Calling `counterA` changes the count in the top box, and `counterB` never sees that change.

There is one more detail to keep in mind, and it will matter a lot in the next section. A closure does not save a copy of what `count` was at the moment `increment` got created. The closure keeps a link to the actual `count` variable:

[Diagram: Two panels side by side. The left panel, labeled "What a closure does NOT do", shows increment holding a little photo of "count = 0" that never changes. The right panel, labeled "What a closure does", shows increment with an orange link into the box where count currently reads 3. Alt: a closure links to the live count variable instead of keeping a frozen snapshot of its old value.]

Whenever `count` changes, the next run of our function sees the new value.

## A Loop That Prints the Wrong Numbers

Here is a piece of code that has confused a whole lot of JavaScript developers over the years. We have a loop that runs three times, and each time through, the loop uses `setTimeout` to schedule a function that prints `i` one second (1000 milliseconds) later:

```javascript
for (var i = 1; i <= 3; i++) {
  setTimeout(function () {
    console.log(i);
  }, 1000);
}

// prints 4, 4, 4
```

We'd expect to see 1, 2, and 3. Instead, we see the number **4** printed three times. Where did that 4 come from? The three functions we pass to `setTimeout` are closures, and each one keeps a link to the variable `i`. The catch is that a variable declared with `var` belongs to the whole surrounding function (or the whole script), so our loop has just one `i` that all three functions share. By the time a full second has passed, our loop is long done, and the last thing our loop did was bump `i` up to 4 before the `i <= 3` check failed:

[Diagram: Three small function shapes labeled "timer 1", "timer 2", and "timer 3", each with an orange link arrow. All three arrows point into a single box containing "i = 4". The console panel below shows 4, 4, 4. Alt: all three timer functions link to the same shared i variable, which is 4 by the time they run.]

If we change `var` to `let`, our loop prints 1, 2, and 3 like we wanted. A variable declared with `let` in a `for` loop gets a fresh copy of itself for each trip through the loop. That gives each of our three functions its very own `i` to close over:

[Diagram: The same three timer functions as the previous diagram, but now each orange link points into its own separate box. The boxes contain "i = 1", "i = 2", and "i = 3". The console panel below shows 1, 2, 3. Alt: with let, each timer function links to its own i variable, so the timers print 1, 2, and 3.]

Nothing about the closures changed between these two versions. What changed is how many `i` variables there were for our closures to link to.

## Where Closures Show Up

Once you know what to look for, you are going to see closures all over the place. Some of the more common places are:

- Event handlers often use closures. A click handler created inside a setup function can keep using that setup function's variables long after the setup code has finished running.
- Timers created with `setTimeout` and `setInterval` rely on closures, just like our loop did.
- Functions that build other functions use closures to remember their settings. A `makeGreeter("Howdy")` call could return a function that always says "Howdy" when we call it.
- Closures let us keep data private, which is the one we'll look at a bit more closely.

In our `makeCounter` example, no code outside of `makeCounter` can reach `count` directly. If we write `counter.count` or try to set `count = 100` from the outside, nothing in the saved box changes. The only way to change `count` is by calling `counter()`:

[Diagram: The saved "makeCounter() box" with "count = 3" inside, surrounded by a solid wall. On the outside, a line of code reading "count = 100" bounces off the wall with a red X. The "counter()" function sits at a small door in the wall with an orange link into the box and a green check mark. Alt: outside code cannot change count directly, and the only way in is through the counter function.]

For many years, this is how a lot of JavaScript code kept data private, and you'll run into this pattern in a bunch of existing code.

## Conclusion

Ok! It is time to wrap things up. Normally, the variables inside a function live in a box that JavaScript throws away once the function finishes running. When we create a function inside another function, the inner function gets a hidden link to the box it was created in. If that inner function outlives the outer function (because we returned it, handed it to `setTimeout`, or attached it to a button), the box stays alive too. That combination of a function and the box of variables it links to is a closure, and it is why our `counter` can keep counting long after `makeCounter` is gone.

Closures do come with a cost. Because a closure keeps its box alive, all of the variables in that box stay in memory for as long as the function is around. If a closure holds on to a giant array and we never let go of that closure (an event listener we forgot to remove is the usual culprit), that giant array is going to stick around too. Debugging can also be a bit meh, since we can't `console.log` a closure's variables from the outside. Chrome's developer tools do list them under **Closure** in the Scope panel when we pause on a breakpoint inside the function.

And with that, our `increment` function has finally escaped Groundhog Day. The next time you see a function that returns another function, you'll know there is a little box of variables tagging along for the ride...and our houseguest on the couch isn't going anywhere until the last function pointing at that box is gone.
