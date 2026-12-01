# Stacks

Think about the last time you pressed Ctrl+Z (or Cmd+Z if you are on a Mac). Whatever you did most recently disappeared. Press it again, and the thing you did right before that disappeared too. Your app never stops to ask which change you'd like to undo. It always grabs the newest one first, and then it keeps walking backwards through your history one step at a time.

If you think about it, that newest-first behavior is a little strange. Almost everywhere else in life, whoever shows up first gets taken care of first. In this article, we'll look at the small data structure that makes newest-first work, build one ourselves in JavaScript, and then see the many places it hides once you know what to look for:

[Levity: a grocery store checkout line where the cashier is pointing past a frustrated customer at the front and waving forward the person who just walked in at the very back, carrying a single banana. Alt: a cashier serving the newest arrival at the back of the line first while the person at the front glares.]

Onwards!

## Mabel's accidental delete

Mabel is writing a shopping list in a notes app. She does four things, in this order:

1. She types the title "Saturday shopping".
2. She makes the title bold.
3. She types "eggs" on the next line.
4. She selects everything and deletes it by accident. Oops.

At this moment, Mabel's note is completely blank, and she would very much like her list back. Before she touches anything, here is what her app has to remember about what just happened:

[Diagram: a horizontal timeline of four labeled boxes, left to right: "1. type title", "2. bold title", "3. type eggs", "4. delete everything". Above the timeline, a small preview of the note after each action: the plain title, the bold title, the bold title plus "eggs", and finally an empty note. Alt: a timeline of Mabel's four actions with a preview of her note after each one, ending in an empty note.]

Mabel presses undo once. She expects the delete to be reversed so her list comes back. If she presses undo again, she expects "eggs" to go away. Press it a third time, and the title should lose its bold. Every press reaches for the most recent thing that hasn't been undone yet.

## Where should the history go?

Before we look at how apps actually do this, let's think about it ourselves for a moment. Whatever we use to store Mabel's actions has to follow these rules:

1. Every time Mabel does something, we add it to the history.
2. When she presses undo, we hand back the most recent action.
3. When she presses undo again, we hand back the action before that one, and so on until the history is empty.

Our first instinct might be to throw everything into a regular array, since we already know how those work. That is a reasonable start. The question is which end of the array we read from. If we read from the front, the first thing we get back is "type title", which is the oldest action and the exact opposite of what Mabel wants. If we read from the back, we get "delete everything", which is correct.

So, reading from the back works. What makes this tricky is that a regular array lets any part of our code reach in anywhere. Some well-meaning function could remove item 2 from the middle of the history, and now undo would skip right over the bold and leave Mabel wondering why her title is still bold. Our undo history only stays correct if everyone agrees to touch just one end of it.

What we really want is a pile with only one open side. New things go on the top. The only thing we are allowed to take off is whatever is sitting on the top. If we want to see what is in the pile, we can peek at the top item, but we can't dig underneath it.

You've seen this pile in real life. Picture the pile of clean plates at a buffet. The kitchen puts freshly washed plates on top, and you take your plate off the top. Nobody slides a plate out from the bottom (at least, nobody who wants to keep the other plates in one piece):

[Diagram: a spring-loaded buffet plate dispenser with five plates. A hand places a plate on top with a downward arrow labeled "add here", and a second hand lifts the top plate with an upward arrow labeled "take from here". The bottom plate has a red X over it with the label "no access". Alt: a plate dispenser where plates are only added to and removed from the top.]

This one-open-end pile has a name in programming, and it's called a **stack**. Because the last thing we put on a stack is always the first thing we take off, you'll often hear stacks described as **LIFO**, which stands for **last in, first out**.

Stacks come with their own vocabulary for the actions we just described:

- Adding an item to the top is called a **push**.
- Removing the item on the top (and getting it back) is called a **pop**.
- Looking at the top item without removing it is called a **peek**.

That's it. There is no "insert in the middle" and no "remove the third item". Those limits are the whole reason a stack is useful, because they make it impossible to scramble the order.

## Walking through Mabel's history

Let's replay Mabel's afternoon, but this time we'll watch her app's undo history as a stack. We'll draw the stack standing up like a pile of plates, with a little arrow marking the top.

### Starting point

Before Mabel types anything, the stack is empty. There is no top yet, because there is nothing to sit on top:

[Diagram: an empty vertical container drawn as an open-topped box, labeled "undoHistory". A gray arrow labeled "top" points at the empty floor of the box. Alt: an empty stack with nothing inside it.]

### Step 1: push "type title"

Mabel types her title. The app pushes that action onto the stack. Since it's the only item, it is both the bottom and the top:

[Diagram: the same open-topped box. One block at the bottom labeled "type title", highlighted green to show it was just added. The "top" arrow now points at this block. Alt: the stack after the first push, holding one item.]

### Step 2: push "bold title"

Mabel bolds the title. The app pushes "bold title", and it lands on top of "type title":

[Diagram: the same box. Bottom block "type title" in neutral gray, a new block "bold title" stacked on it in green. The "top" arrow has moved up to "bold title". Alt: the stack holding two items with bold title on top.]

### Step 3: push "type eggs"

Mabel types "eggs". Another push, and the stack grows by one more block:

[Diagram: the same box. From bottom to top: "type title" (gray), "bold title" (gray), "type eggs" (green). The "top" arrow points at "type eggs". Alt: the stack holding three items with type eggs on top.]

### Step 4: push "delete everything"

Then comes the accident. Mabel deletes her whole note, and the app dutifully pushes that action onto the stack too:

[Diagram: the same box. From bottom to top: "type title", "bold title", "type eggs" (all gray), and "delete everything" (green, with a small warning icon). The "top" arrow points at "delete everything". Alt: the stack holding four items with delete everything on top.]

Take a mental snapshot of this stack, because it is the full history we will be undoing. The oldest action is at the bottom, and the newest one is at the top.

### Step 5: peek

Some apps show a tooltip on the undo button, something like "Undo delete". To show that label, the app needs to know what is on top of the stack without actually undoing anything. That is a peek. The app looks at the top block, reads "delete everything", and leaves the stack exactly as it was:

[Diagram: the same four-block stack, unchanged. A magnifying glass hovers over the top block "delete everything", with a speech bubble that reads "Undo delete everything". No blocks are highlighted green. Alt: peeking at the top item of the stack without changing it.]

### Step 6: pop

Mabel presses undo. The app pops the top item off the stack, gets back "delete everything", and reverses it. Mabel's list reappears:

[Diagram: the same box, now with three blocks: "type title", "bold title", "type eggs". The "delete everything" block floats above the box with an upward arrow and is faded out. The "top" arrow has moved down to "type eggs". A small note preview beside the box shows the bold title and "eggs" restored. Alt: popping the delete action off the stack and restoring Mabel's note.]

Notice that the app never had to search for the right action. The right action was simply whatever sat on top. If Mabel pressed undo again, the next pop would hand back "type eggs", and the one after that would hand back "bold title". That is exactly the order she expected back when we first met her.

### Step 7: a new action after an undo

There is one more case that trips people up. Suppose Mabel doesn't press undo again. Instead, she types "milk" on a new line. The app pushes "type milk" onto the stack, right on top of "type eggs":

[Diagram: the same box. From bottom to top: "type title", "bold title", "type eggs" (gray), "type milk" (green). The "top" arrow points at "type milk". The earlier "delete everything" block is nowhere to be seen. Alt: the stack after pushing a new action following an undo.]

The "delete everything" action is gone for good. It got popped off in Step 6, and nothing put it back. That's usually what we want, since nobody needs to redo an accidental delete, but hold onto that thought, because we'll come back to it when we talk about redo.

## The same stack, lying on its side

So far, we've drawn our stack standing up. When we write the code, though, we're going to store the stack in a plain JavaScript array, and arrays are usually drawn sideways. Here is Mabel's stack from Step 7, drawn both ways:

[Diagram: on the left, the vertical four-block stack from Step 7 with the "top" arrow on "type milk". On the right, a horizontal array with four cells labeled with indexes 0 to 3: "type title", "bold title", "type eggs", "type milk". The "top" arrow points at index 3, and a dashed line connects each vertical block to its matching array cell. Alt: the same stack drawn vertically and as a horizontal array, with the top of the stack at the end of the array.]

The bottom of the stack is index 0, and the top of the stack is the last item in the array. This means that pushing onto our stack is the same as adding to the end of the array, and popping from our stack is the same as removing from the end of the array.

Could we have used the front of the array as the top instead? We could, but it would be slower. When we add or remove an item at index 0, every other item in the array has to shift over by one position and get a new index. With four items, that doesn't matter. With four hundred thousand items, it starts to add up. When we work at the end of the array, nothing else has to move.

## The code

What we just did was walk through Mabel's afternoon one push and one pop at a time, and we saw that a stack is really an array where we promise to only touch the end. Pretty neat, right? Now that we've seen how a stack behaves visually, it is time to go one level deeper and look at the code that brings all of this to life!

Here is our `Stack` class:

```javascript
class Stack {
  #items = [];

  push(item) {
    this.#items.push(item);
  }

  pop() {
    return this.#items.pop();
  }

  peek() {
    return this.#items[this.#items.length - 1];
  }

  isEmpty() {
    return this.#items.length === 0;
  }

  get size() {
    return this.#items.length;
  }
}
```

Let's walk through it. We store our items in an array called `#items`. The `#` in front of the name makes it a private field, which means code outside of our class can't reach in and read or change the array directly. This is how we enforce the "only touch the top" rule from earlier. The only ways in and out are the methods we choose to provide.

Our `push` method takes the item we want to add and puts it at the end of the array, which is the top of our stack. Our `pop` method removes the item at the end of the array and returns it, so whoever called `pop` gets the item back. The `peek` method returns that same last item, but because it only reads `this.#items[this.#items.length - 1]`, nothing gets removed.

The rest of the class is small helpers. The `isEmpty` method returns `true` when there is nothing in the stack, and `size` tells us how many items are in it. We wrote `size` as a getter (that's what the `get` keyword does), so we can read it like a property with `myStack.size` instead of calling it like a function.

Now let's replay Mabel's afternoon with real code:

```javascript
const undoHistory = new Stack();

undoHistory.push("type title");
undoHistory.push("bold title");
undoHistory.push("type eggs");
undoHistory.push("delete everything");

console.log(undoHistory.size);   // 4
console.log(undoHistory.peek()); // "delete everything"

const undone = undoHistory.pop();
console.log(undone);             // "delete everything"
console.log(undoHistory.peek()); // "type eggs"
console.log(undoHistory.size);   // 3
```

Paste both snippets into your browser's developer console and run them. You should see the size go from 4 down to 3, and the top of the stack change from "delete everything" to "type eggs" right after the pop. That's Step 5 and Step 6 from our walkthrough, printed out line by line.

> **Note: What happens if we pop an empty stack?**
> Our `pop` method passes the work along to the array's own `pop`, and an empty array's `pop` returns `undefined`. Our `peek` does the same thing when there is nothing to look at. Some stack implementations throw an error instead, because popping an empty stack is often a sign of a bug. Returning `undefined` is the gentler choice, but it does mean our calling code has to check `isEmpty()` first when it cares about the difference.

You might be wondering why we bothered writing a class at all, since JavaScript arrays already have `push` and `pop` built in. That's a fair question, and the honest answer is that for a quick script, a plain array is totally fine. The class earns its keep in bigger programs, where it tells everyone reading the code "this is a stack, treat it like one" and makes it impossible to accidentally `splice` something out of the middle of Mabel's history.

## Adding redo with a second stack

Remember that "delete everything" action that vanished in Step 7? Most apps let us bring an undone action back with a redo command (Ctrl+Y or Ctrl+Shift+Z, depending on the app). As it turns out, redo needs no new data structure at all. It is just a second stack.

When Mabel undoes something, we pop it off the undo stack and push it onto a redo stack. When she redoes something, we pop it off the redo stack and push it back onto the undo stack. Here is what that looks like right after Mabel undoes her accidental delete and then undoes "type eggs" too:

[Diagram: two open-topped boxes side by side. The left box is labeled "undoHistory" and holds, from bottom to top, "type title" and "bold title", with its "top" arrow on "bold title". The right box is labeled "redoHistory" and holds, from bottom to top, "delete everything" and "type eggs", with its "top" arrow on "type eggs". A curved arrow from the left box to the right box is labeled "undo: pop here, push there", and a curved arrow going back is labeled "redo: pop here, push there". Alt: an undo stack and a redo stack, with undone actions moving from the undo stack to the redo stack.]

Look at the redo stack. "type eggs" is on top because it was the most recently undone action, so it is the first thing redo will bring back. The same last in, first out rule works in both directions.

There is one more rule, and it's the thought we held onto earlier. When Mabel does something brand new, like typing "milk", the redo stack gets cleared out. Her history has branched off in a new direction, and redoing an action from the old branch would make a mess of her note.

Here is the code:

```javascript
const undoHistory = new Stack();
let redoHistory = new Stack();

function doAction(action) {
  undoHistory.push(action);
  redoHistory = new Stack();
}

function undo() {
  if (undoHistory.isEmpty()) {
    return;
  }

  const action = undoHistory.pop();
  redoHistory.push(action);
  console.log(`Undid: ${action}`);
}

function redo() {
  if (redoHistory.isEmpty()) {
    return;
  }

  const action = redoHistory.pop();
  undoHistory.push(action);
  console.log(`Redid: ${action}`);
}
```

The `doAction` function pushes the new action and then throws away the old redo stack by replacing it with a fresh, empty one. That's why we declared `redoHistory` with `let` instead of `const`. Both `undo` and `redo` check `isEmpty()` first, so pressing undo with nothing left to undo quietly does nothing instead of pushing `undefined` onto the other stack.

Give it a try. Because we're reusing the name `undoHistory`, refresh the page first to get a clean console, then paste in the `Stack` class, the code above, and these lines:

```javascript
doAction("type title");
doAction("bold title");
doAction("type eggs");
doAction("delete everything");

undo();                  // Undid: delete everything
undo();                  // Undid: type eggs
redo();                  // Redid: type eggs
doAction("type milk");
redo();                  // nothing happens
```

That last `redo()` prints nothing. Typing "milk" cleared the redo stack, so the accidental delete is gone for good, which is exactly what Mabel wants.

## How fast is a stack?

We already got a feel for this when we turned the stack on its side. A push only adds one item to the end of the array. A pop only removes one item from the end. A peek only reads one item. None of them care how many other items are sitting underneath, so Mabel's 4-item history and a 4-million-item history take about the same amount of time per push or pop.

In Big-O terms, that means `push`, `pop`, `peek`, `isEmpty`, and `size` all run in **constant time**, written as **O(1)**. There is one small asterisk on `push`. Behind the scenes, a JavaScript array occasionally runs out of reserved space and has to move to a bigger block of memory. That one push is slower, but it happens rarely enough that, averaged over many pushes, the cost per push is still constant. You'll see this described as **amortized O(1)**.

The tradeoff is everything a stack doesn't let us do. If Mabel wanted to undo only the bold and keep everything after it, a stack can't help her. We'd have to pop items off one at a time until we reached the bold, which takes **O(n)** time for a stack with n items, and then push the others back on. Searching for a specific item has the same problem. So basically, stacks are fantastic when all we care about is the newest item. When we need to get at something in the middle, they're honestly a bit meh.

> **Note: Stacks don't have to be arrays**
> We used an array because JavaScript gives us a fast one for free. Stacks are also commonly built from a linked list, where each item points to the item below it and the top of the stack is the head of the list. Pushes and pops are still O(1) because they only ever touch the head. The array version is usually faster in practice because its items sit next to each other in memory.

## Where stacks show up

Now that we know what a stack looks like, we can start spotting them in places that have nothing to do with undo buttons.

### The call stack

Every time JavaScript calls a function, it needs to remember where to come back to when that function finishes. It keeps track of this using, you guessed it, a stack, called the **call stack**. Take a look at this code:

```javascript
function makeBreakfast() {
  brewCoffee();
  console.log("Breakfast is ready!");
}

function brewCoffee() {
  boilWater();
  console.log("Coffee is ready!");
}

function boilWater() {
  console.log("Water is boiling!");
}

makeBreakfast();
```

When we call `makeBreakfast`, it gets pushed onto the call stack. It immediately calls `brewCoffee`, which gets pushed on top. That calls `boilWater`, which gets pushed on top of that. Here is the call stack at its tallest:

[Diagram: an open-topped box labeled "call stack" holding, from bottom to top, "makeBreakfast", "brewCoffee", and "boilWater", with the "top" arrow on "boilWater". Beside it, a console panel shows the single line "Water is boiling!". Alt: the call stack with three function calls stacked, and boilWater on top.]

The `boilWater` function finishes first, so it gets popped off, and JavaScript returns to `brewCoffee`, which is now on top. Then `brewCoffee` finishes and gets popped, and we're back in `makeBreakfast`. That's why the console prints "Water is boiling!", then "Coffee is ready!", then "Breakfast is ready!". This means the function we called last is the one that finished first, which is our last in, first out rule all over again.

The call stack has a size limit. If a function keeps calling itself and never stops, it keeps pushing new calls onto the stack until there is no room left. In Chrome, this shows up as an error that reads `RangeError: Maximum call stack size exceeded`. This is the famous **stack overflow**, and yes, it's where the website got its name:

[Levity: a teetering tower of pancakes taller than the chef stacking them, each pancake labeled "recursiveFunction()", with one more pancake mid-air on the spatula as the tower starts to tip. Alt: a chef adding one pancake too many to a towering stack labeled with the same recursive function call, about to topple.]

### Checking for balanced brackets

Code editors highlight a mismatched bracket the moment we type one. A simple version of that check uses a stack. Every time we see an opening bracket, we push it. Every time we see a closing bracket, we pop, and the popped bracket had better be the matching opener. If it isn't, or if the stack is empty when we try to pop, the brackets are unbalanced:

```javascript
function isBalanced(text) {
  const openers = new Stack();
  const pairs = { ")": "(", "]": "[", "}": "{" };

  for (const character of text) {
    if (character === "(" || character === "[" || character === "{") {
      openers.push(character);
    } else if (character in pairs) {
      if (openers.pop() !== pairs[character]) {
        return false;
      }
    }
  }

  return openers.isEmpty();
}

console.log(isBalanced("{ items: [1, 2, (3)] }")); // true
console.log(isBalanced("{ items: [1, 2, (3]) }")); // false
console.log(isBalanced("(("));                     // false
```

The stack works here for the same reason it worked for Mabel. The most recently opened bracket is always the one that needs to close next. In the second example, we open `{`, `[`, and `(`, and then we hit `]`. The top of the stack is `(`, which doesn't match, so we return `false`. In the third example, every bracket opens and nothing closes, so the loop ends with items still on the stack and `isEmpty()` returns `false`. This is a toy version, of course. A real editor also has to skip over brackets that appear inside strings and comments, which our function happily miscounts.

### The browser's back and forward buttons

Your browser's back and forward buttons work just like Mabel's undo and redo. Each page you visit gets pushed onto a back stack. Pressing back pops the current page and pushes it onto a forward stack. Clicking a new link clears the forward stack, for the same reason Mabel typing "milk" cleared her redo stack.

### Exploring mazes and graphs

When a program explores a maze, it often follows one path as deep as it can go, and when it hits a dead end, it backs up to the most recent spot where it had a choice. "The most recent spot" is a big hint that a stack is involved. This approach is called depth-first search, and it is something we will explore in a future tutorial!

## Conclusion

We started with a button most of us press without thinking, and it turned out that the undo button is a stack in disguise. In our case, every action Mabel took got pushed on top, and every undo popped the newest action back off. What makes a stack work so well here is how little it lets us do. Because we can only ever touch the top, the newest item is always the next one out, and nothing can sneak in and scramble the order.

In JavaScript, building one takes a handful of lines on top of an array, and every operation runs in constant time as long as we keep the top at the end of the array. The limitation is the flip side of that same rule. The moment we need the third item from the top, or need to find something buried at the bottom, a stack makes us pop our way down to it, and that's when it is time to reach for a different data structure.

Next up in this series is the stack's close cousin, the queue, which serves whoever showed up first. That cashier from the beginning of the article will be very relieved.
