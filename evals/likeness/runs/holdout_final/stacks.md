# Stacks

If you have ever pressed Ctrl+Z (or Cmd+Z) a dozen times in a row to rescue a paragraph you accidentally deleted, you have relied on something pretty clever. Each press undoes the most recent change first. The next press undoes the change before that, and so on. The back button in our browser behaves the same way, taking us to the page we were on most recently and walking us further back with each click.

Behind both of these features is one small rule about the order in which we put things away and take them back out. In this article, we are going to learn what that rule is, walk through it one step at a time, and build our own version in JavaScript.

Onwards!

## A Pile of Pancakes

Picture a plate of freshly made pancakes. When a new pancake comes off the griddle, we place it on top of the pile. When it is time to eat, we take a pancake off the top as well. We don't reach into the middle of the pile, and we definitely don't try to yank one out from the bottom:

[Levity: a tall pile of pancakes mid-collapse, with a fork that has just pulled out the bottom pancake, butter and syrup flying in every direction. Alt: a pancake tower toppling over because someone pulled the bottom pancake out first.]

Let's label each pancake with the order in which we made them. Our pile looks as follows:

[Diagram: a vertical pile of four pancakes on a plate, labeled 1 at the bottom through 4 at the top. A green arrow points down onto pancake 4 labeled "add here", and a second arrow points up and away from pancake 4 labeled "remove here". Alt: four numbered pancakes in a pile, with adding and removing both happening at the top.]

Pancake **4** was the last one we added, and pancake 4 is going to be the first one we eat. Pancake **1** has been sitting at the bottom the whole time (getting cold, sadly), and pancake 1 will be the very last one to go. This ordering has a name. It is called **last in, first out**, or **LIFO** for short.

A data structure that stores items with this exact behavior is known as a **stack**. All of the action in a stack happens at one end, and we call that end the **top**. We can add an item to the top, and we can remove the item that is at the top. That's pretty much it! There is no way to reach into the middle of a stack. That might sound limiting, and we will see in a little bit why this limit is exactly what we want for things like undo and the back button.

## Pushing Items Onto Our Stack

Pancakes are tasty, but they are hard to write code for. For the rest of this article, we are going to use our stack to keep track of the pages we visit in a browser. When we start, our stack is empty:

[Diagram: an empty vertical container that is open at the top, labeled "history". A small "top" pointer on the right points at nothing. Alt: an empty stack named history.]

The first page we visit is **Home**. We add Home to our stack, and since Home is the only item, Home is also the item at the top:

[Diagram: the same container with one box labeled "Home" resting at the bottom. The "top" pointer now points at Home. Alt: a stack with a single item, Home, which is also the top.]

Next, we click a link and land on the **Articles** page. Our Articles page goes right on top of Home:

[Diagram: the same container with Home at the bottom and Articles above it. Articles is highlighted green as the newly added item, and the "top" pointer has moved up to Articles. Alt: Articles added on top of Home, with Articles now the top.]

Let's pick up the pace a little. We visit **Data Structures** and then **Stacks**, and each new page lands on top of the page before it:

[Diagram: the same container with four boxes stacked from bottom to top: Home, Articles, Data Structures, Stacks. Stacks is highlighted green, and the "top" pointer points at Stacks. Alt: four pages in the stack, with Stacks at the top.]

What we have been doing so far is adding an item to the top of our stack, and this operation is called a **push**. We've just pushed four pages. Each push only ever touched the top of our stack, so the Home page never moved. Home didn't need to know that three other pages were piled on top of it, and the same will be true for every push we make from here on.

## Popping Items Off the Top

At this point, we're reading the Stacks page, and we hit the back button. Our browser needs to figure out where to send us. The page we are leaving is Stacks, and Stacks sits at the top, so we remove that page:

[Diagram: the same container. The Stacks box is lifted out above the container with a red arrow pointing up and away. Home, Articles, and Data Structures remain, and the "top" pointer now points at Data Structures. Alt: Stacks removed from the top, leaving Data Structures as the new top.]

Data Structures is now at the top of our stack, and that's the page our browser shows us. Removing the item at the top of a stack is called a **pop**.

We hit the back button one more time, and we pop Data Structures:

[Diagram: the same container. Data Structures is lifted out with a red arrow, Home and Articles remain, and the "top" pointer points at Articles. Alt: Data Structures removed, leaving Articles as the new top.]

Now, what if we wanted to jump from here straight back to Home and skip Articles entirely? Can our stack do that? Not with a pop, it can't. Home is buried underneath Articles, and the only item a stack lets us remove is the one sitting at the top:

[Diagram: the same container with Home at the bottom and Articles at the top. A hand reaches in from the side toward Home and is blocked by a large red X. Alt: Home cannot be removed directly because Articles is on top of it.]

To get to Home, we have to pop Articles first. There's one more situation our code will need to handle. If we keep popping until our stack is empty, there will be nothing left to pop. Instead of blowing up, our stack should hand back `undefined` to let us know that there is nothing there.

## Peeking at the Top

Sometimes we want to know what is at the top of our stack without removing anything. Our browser does this all the time, because our browser has to know which page to display without throwing that page away. This operation is called a **peek**:

[Diagram: the same container with Home at the bottom and Articles at the top. A magnifying glass hovers over Articles, and Articles stays in place with no arrow moving it. Alt: peeking at Articles without removing it from the stack.]

A peek leaves our stack exactly as it was before. With that, we have seen all of the operations a stack supports:

- Push adds a new item to the top of the stack.
- Pop removes the item at the top and hands it back to us.
- Peek tells us what the item at the top is without removing it.
- We can also ask for the size of the stack or check whether it is empty.

## Building a Stack in JavaScript

What we just did was watch a pile of browser pages grow from the top and shrink from the top, one push and one pop at a time. Now that we have a feel for how a stack behaves, it's time to turn all of these pictures into real code!

The good news is that JavaScript arrays already know how to add and remove items at their end. If we treat the end of our array as the top of our stack, the array's own `push` and `pop` methods do almost exactly what we want. Below is what our stack looks like when we wrap an array inside a class:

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
    return this.#items.at(-1);
  }

  isEmpty() {
    return this.#items.length === 0;
  }

  get size() {
    return this.#items.length;
  }
}
```

Our `Stack` class stores all of its items in an array called `#items`. The `#` at the front makes this array private, which means code outside of our class can't reach in and mess with the items in the middle. The only way in or out is through the methods we provide, and this is what keeps our stack behaving like a stack.

The rest of the class is mostly the array doing the heavy lifting. The last item in our `#items` array is the top of our stack, and this will make more sense if we picture our array tipped on its side:

[Diagram: on the left, a horizontal array ["Home", "Articles", "Data Structures", "Stacks"] with index labels 0 through 3. On the right, the same four items rotated into a vertical stack, with index 3 (Stacks) at the top and index 0 (Home) at the bottom. A curved arrow connects the end of the array to the top of the stack. Alt: the end of the array maps to the top of the stack.]

Our `peek` method uses `at(-1)` to read the last item in the array, and the negative index simply means "count from the end." If our array is empty, `at(-1)` gives us `undefined`. The array's `pop` method behaves the same way when there is nothing to remove, so the empty case we talked about earlier is handled for free.

Here is our stack in action with the same four pages we walked through earlier:

```javascript
let history = new Stack();

history.push("Home");
history.push("Articles");
history.push("Data Structures");
history.push("Stacks");

console.log(history.peek()); // Stacks
console.log(history.size);   // 4

history.pop();               // back button!
console.log(history.peek()); // Data Structures

history.pop();               // back button again
console.log(history.peek()); // Articles
console.log(history.size);   // 2
```

If you paste both of these snippets into your browser's developer console, you'll see Stacks, 4, Data Structures, Articles, and 2 printed out, and that matches what we saw in our diagrams. Try calling `history.pop()` a few more times. Once Home is gone, every pop and peek returns `undefined`.

## Why Not Just Use an Array?

If our stack is really just an array wearing a costume, why do we bother with a class at all? One reason is the restriction itself. An array lets anyone call `splice` and pull an item out of the middle, which is the kind of mistake that would quietly scramble someone's undo history. Our `Stack` class simply doesn't allow that.

The other reason has to do with which end of the array we treat as the top. We could have used `unshift` and `shift` to add and remove items at the front of the array instead. That would work, but adding to the front is a lot slower, because every item already in the array has to shift over by one position to make room:

[Diagram: two rows. The top row shows `push("Stacks")` adding a box to the end of a four-item array, with no other boxes moving. The bottom row shows `unshift("Stacks")` adding a box to the front, with all four existing boxes sliding one slot to the right and their indexes changing from 0-3 to 1-4. Alt: push touches only the end of the array, while unshift moves every existing item.]

With `push` and `pop`, nothing else in the array moves. This means that adding or removing an item takes the same amount of time whether our stack holds 4 pages or 4 million of them. Here is how all of our stack operations perform:

| Operation | Running time |
| --- | --- |
| push | O(1) |
| pop | O(1) |
| peek | O(1) |
| size / isEmpty | O(1) |
| find an item by value | O(n) |

That last row is the one place where stacks are a bit meh. If we ever need to find a specific item, we have to look through the items one by one, and that gets slower as our stack grows.

> **Note: Is push really always O(1)?**
> Almost. Every so often, a JavaScript array runs out of the memory it set aside and needs to move to a bigger block, which takes longer. This happens rarely enough that, averaged over a lot of pushes, each push still works out to O(1). You'll sometimes see this called amortized O(1).

## Stacks in the Wild

Now that we know how stacks work, we can start spotting them all over the place. Here are a few of the more common ones:

- Undo in a text editor pushes each change onto a stack, and pressing undo pops the most recent change off.
- The browser's back and forward buttons use two stacks that pass pages back and forth.
- The JavaScript engine uses a stack (aka the **call stack**) to keep track of which function is currently running.
- Code editors and compilers use a stack to check that brackets like `(`, `[`, and `{` are matched up correctly.

The back and forward buttons are worth a closer look, because they use two stacks working together. When we pop a page off our back stack, our browser pushes that same page onto a forward stack:

[Diagram: two vertical containers side by side, labeled "back" and "forward". The back stack holds Home and Articles. The forward stack holds Stacks at the bottom and Data Structures at the top. A curved arrow shows Data Structures moving from the top of the back stack to the top of the forward stack. Alt: going back pops a page off the back stack and pushes it onto the forward stack.]

Pressing forward does the opposite and moves a page from the forward stack back onto the back stack. If we click a link to a brand new page, the browser empties the forward stack, and this is why the forward button grays out right after we click a fresh link.

The call stack works in a very similar way. Every time one of our functions calls another function, the JavaScript engine pushes the new function onto the call stack, and when that function returns, the engine pops the function off and goes back to whatever is now at the top:

[Diagram: a vertical call stack with three boxes from bottom to top: "main()", "showPage()", "formatTitle()". The top box, formatTitle(), is highlighted as currently running, and a dashed arrow labeled "returns" points from it back down to showPage(). Alt: the call stack with formatTitle running on top of showPage and main.]

If a function keeps calling itself forever, the call stack keeps growing until the engine gives up and throws an error that reads **Maximum call stack size exceeded**. This is the famous stack overflow:

[Levity: a cartoon of a very tall, wobbling pile of pancakes reaching past the ceiling, with a small browser window at the bottom showing "RangeError: Maximum call stack size exceeded". Alt: an impossibly tall pancake stack labeled with the JavaScript stack overflow error.]

Bracket matching is a fun one to build ourselves with the `Stack` class we already wrote. When we see an opening bracket, we push that bracket onto our stack. When we see a closing bracket, we pop the most recent opening bracket and check that the two belong together. For the text `{[()]}`, our stack grows and shrinks as follows:

[Diagram: a row of six frames, one per character of "{[()]}". Frames 1 to 3 push "{", then "[", then "(" so the stack grows to three items. Frames 4 to 6 pop "(", then "[", then "{" as the matching closing brackets arrive, each pair marked with a green check, and the stack ends empty. Alt: the stack growing and shrinking as the brackets in {[()]} are matched.]

Here is what that looks like in code:

```javascript
function isBalanced(text) {
  let stack = new Stack();
  let pairs = { ")": "(", "]": "[", "}": "{" };

  for (let char of text) {
    if (char === "(" || char === "[" || char === "{") {
      stack.push(char);
    } else if (char in pairs) {
      if (stack.pop() !== pairs[char]) {
        return false;
      }
    }
  }

  return stack.isEmpty();
}

console.log(isBalanced("{[()]}")); // true
console.log(isBalanced("{[(])}")); // false
console.log(isBalanced("(("));     // false
```

The `pairs` object tells us which opening bracket each closing bracket expects. If a pop hands back the wrong opening bracket (or `undefined`, because our stack was already empty), the brackets aren't balanced. At the very end, our stack has to be empty too. If our stack still has items in it, some opening bracket never found a partner, and that is exactly what happens with `"(("`.

## Conclusion

Alright, we've finally reached the bottom of our pile! A stack is a data structure where we add items to the top and remove items from the top, so the last item we put in is always the first item we get back out. Because all of the work happens at one end, push, pop, and peek are all O(1), whether our stack has a handful of items or a whole bunch of them. That one rule is what lets undo, the back button, the call stack, and our bracket checker work the way they do.

Stacks are a poor fit when the oldest item needs to come out first. If we are handling print jobs or people waiting in line for coffee, serving the newest arrival first would make a lot of folks very grumpy. For those situations, we want a queue, where items come out in the same order they went in. Queues are the natural next stop after stacks, and they are going to feel very familiar now that you have pushed and popped your way through this article.

In the meantime, I have a pile of pancakes waiting for me...and I will be eating them starting from the top.
