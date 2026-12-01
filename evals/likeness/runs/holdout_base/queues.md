# Queues

Think about the last time you stood in line for something. Maybe it was for coffee, or maybe it was for a roller coaster that lasted 90 seconds after a 45-minute wait. Nobody had to explain the rules to you. Whoever got there first gets helped first, and anybody who shows up later goes to the back.

As it turns out, a lot of software runs on that exact same rule. Print jobs, keyboard presses, network requests, and even the callbacks in your JavaScript code all wait their turn like this. In this article, we'll learn how to model wait-your-turn behavior in our own code, build a JavaScript version of it that stays fast even when the line gets very VERY long, and figure out when it is the right tool to reach for.

Onwards!

## Waiting in line at the taco truck

Let's start with something that has nothing to do with code. There is a taco truck parked outside our office, and it is run by Rosa. Rosa makes one order at a time, and she is very serious about fairness. Whoever walks up to the window first gets served first.

Right now, it is 11:58am and nobody is waiting yet (the lunch rush hasn't hit). Here is what Rosa's truck and its very empty line look like:

[Diagram: A side view of a taco truck with a service window on its left side. Rosa is drawn leaning out of the window. To the right of the window is an empty stretch of sidewalk with a faint dashed outline showing where a line would form. A small clock on the side of the truck reads 11:58. Alt: Rosa's taco truck at 11:58am with nobody waiting in line.]

A minute later, Priya walks up. She's the only one there, so she stands right at the window. Then Marcus arrives and stands behind Priya. Then Wen arrives and stands behind Marcus. Our line now looks like this:

[Diagram: Same taco truck, same sidewalk, same dashed outline. Three people now stand in a row to the right of the window: Priya closest to the window, then Marcus, then Wen at the far right. A label reading "front" points at Priya, and a label reading "back" points at Wen. The clock reads 11:59. Alt: Priya, Marcus, and Wen standing in line, with Priya at the front by the window and Wen at the back.]

When Rosa finishes Priya's order, Priya grabs her tacos and leaves. Marcus is now at the front of the line. A few seconds later, Diego shows up. He doesn't squeeze in next to Marcus or slip in between anybody. He goes to the back, right behind Wen.

If we watch this line long enough, we'll notice that every change to it happens in one of two places. New people only ever join at the back. People only ever leave from the front. Nobody leaves from the middle, and nobody joins at the front (at least not without getting some very dirty looks).

This wait-your-turn arrangement has a name in computer science, and it's called a **queue**. A queue is a collection of items where we add new items to the back and remove items from the front. Because the first item that goes in is always the first item that comes out, you'll often see queues described as **FIFO** (aka First In, First Out).

There really isn't much more to the idea than that. A queue behaves just like the line at Rosa's truck, and it follows the same rules every polite line in the world follows. Rosa, being Rosa, has even made the rules official:

[Levity: Diego, wearing sunglasses, is trying to sneak in front of Marcus while whistling innocently. Rosa is glaring at him from the window and pointing at a hand-painted sign on the truck that reads "FIFO: First In, First Out. No exceptions. Yes, you, Diego." Alt: Rosa catches Diego trying to cut in line and points at a sign spelling out First In, First Out, with a note calling out Diego by name.]

## The things a queue can do

Before we write any code, let's put names to the actions we saw at the taco truck. A queue supports a small set of operations, and each one maps to something Rosa's customers already did:

- Adding an item to the back of the line is called **enqueue**. This is Diego walking up and standing behind Wen.
- Removing the item at the front of the line and getting it back is called **dequeue**. This is Rosa serving Priya, after which Priya leaves the line.
- Looking at the item at the front without removing it is usually called **peek**. This is Rosa glancing out the window to see who's next.
- Asking how many items are in the line, or whether the line is empty, rounds things out. Rosa does this when she's deciding whether she has time to restock the salsa.

To make these operations easier to follow, let's trade the drawing of the sidewalk for something simpler. From here on, each person is a box, the front of the line is on the left, and the back of the line is on the right. The line we had at 11:59 looks like this in our new drawing:

[Diagram: Three boxes in a horizontal row labeled Priya, Marcus, and Wen from left to right. An arrow labeled "dequeue (front)" points out of the left side of the Priya box. An arrow labeled "enqueue (back)" points into the right side of the Wen box. Alt: The line represented as three boxes, Priya, Marcus, and Wen, with removals happening on the left and additions happening on the right.]

Let's walk through what happens to these boxes as the lunch rush continues.

### Step 1: Rosa serves Priya

Rosa finishes Priya's tacos, so we **dequeue**. The dequeue operation removes Priya from the front and hands her back to us, which is how Rosa knows whose name to call out:

[Diagram: Same row of boxes. The Priya box has slid off the left end and is drawn faded with a check mark and the label "returned: Priya". Marcus and Wen remain, with Marcus now under the "front" label. Alt: Priya is removed from the front of the line and returned, leaving Marcus at the front and Wen behind him.]

Marcus is now at the front, and Wen is right behind him. Nothing else about the line changed.

### Step 2: Rosa peeks at who's next

Before starting the next order, Rosa wants to know who she's cooking for. She doesn't want to remove anybody yet, so she **peeks**:

[Diagram: Same two boxes, Marcus and Wen. A small eye icon above the Marcus box has a label reading "peek returns: Marcus". Both boxes are unchanged and nothing is faded. Alt: Peeking at the line returns Marcus without removing anyone.]

Peek gives us Marcus, but Marcus stays right where he is. This is the big difference between peek and dequeue. Dequeue gives us the front item and takes it out of the line. Peek just tells us who is there.

### Step 3: Diego joins the line

Diego arrives, so we **enqueue** him. He goes to the back, behind Wen:

[Diagram: Three boxes now, Marcus, Wen, and Diego from left to right. The Diego box is highlighted in a bright color to show it is the newly added item, with a small arrow coming in from the right labeled "enqueue: Diego". The "front" label is still on Marcus and the "back" label has moved to Diego. Alt: Diego is added to the back of the line behind Wen, while Marcus stays at the front.]

If we asked our queue how many people are waiting right now, the answer would be **3**. If we asked whether it is empty, the answer would be a big **Nope**.

> **Note: How is this different from a stack?**
> If you've already read about stacks, this might feel familiar. A stack also adds and removes items, but it does both from the same end, so the last item in is the first item out (LIFO). A queue adds at one end and removes from the other. If Rosa ran her truck like a stack, Diego would get his tacos before Marcus did, and Marcus would probably leave a very angry review.

## Building a queue with an array

What we just did was walk through every operation a queue supports using nothing more than Rosa's lunch line. Now that we've seen how a queue behaves, it is time to go one level deeper and look at how we can build one in JavaScript!

If you had to build a queue right now, what would you reach for? Take a guess before reading on. There's a good chance you picked an array, and that's a perfectly reasonable first choice. JavaScript arrays have a `push` method that adds an item to the end and a `shift` method that removes the item at the beginning and returns it. Those sound a lot like enqueue and dequeue.

Here is our lunch line built with an array:

```javascript
const line = [];

// enqueue
line.push("Priya");
line.push("Marcus");
line.push("Wen");

// peek
console.log(line[0]); // Priya

// dequeue
console.log(line.shift()); // Priya

line.push("Diego");

console.log(line);        // ["Marcus", "Wen", "Diego"]
console.log(line.length); // 3
```

This works! The first item we push is the first item we shift out, so our array behaves like a queue. For a lot of everyday code, this is all you need, and you'll see this push-and-shift pattern all over the place.

So, are we done? As it turns out, not quite.

### The trouble with shift

To see the problem, we need to remember how arrays store their items. Every item in an array lives at a numbered position (an index), and the first item is always at index 0. When we call `shift`, the item at index 0 goes away. The array still needs something at index 0, though, so every remaining item has to move down by one position.

This is what happens to our array when Rosa serves Priya:

[Diagram: Top row shows an array with three slots labeled index 0, 1, and 2 holding Priya, Marcus, and Wen. Priya is crossed out in red. Bottom row shows the same array after shift: index 0 holds Marcus and index 1 holds Wen. Curved arrows go from Marcus at index 1 down to index 0 and from Wen at index 2 down to index 1, each arrow labeled "move". Alt: After shift removes Priya, Marcus moves from index 1 to index 0 and Wen moves from index 2 to index 1.]

With three people in line, a dequeue causes two moves. That's no big deal. Now imagine Rosa's truck goes viral and there are 100,000 people waiting. Every time Rosa serves one person, the other 99,999 people all have to shift down by one position. Then she serves the next person, and 99,998 people move. The amount of work each dequeue does grows with the length of the line:

[Levity: A line of people stretching all the way over the horizon, each person mid-shuffle taking one tiny step forward. Somewhere around person 40,000, a man asks his neighbor "Did we just move again?" and the neighbor replies "We move every time. That's all we do." Alt: An absurdly long line where everyone shuffles one step forward each time a single person gets served, and two people in the middle complain that moving is all they ever do.]

To be fair to our arrays, some JavaScript engines have clever tricks that can make `shift` faster in certain situations. Those tricks aren't something the language promises, though, and we can't count on them. If we want a queue that stays fast no matter how long the line gets, we need a different approach.

## A faster queue with ticket numbers

What if nobody had to move at all?

Let's go back to Rosa. On her busiest days, she stops asking people to shuffle forward and instead installs a ticket dispenser, the kind you see at a deli counter. Every customer who walks up takes the next numbered ticket. Rosa keeps two numbers written on a small whiteboard. One number is the ticket she is serving now. The other number is the next ticket the dispenser will hand out.

Here is Rosa's whiteboard after Priya, Marcus, and Wen take their tickets:

[Diagram: Rosa's truck with a red ticket dispenser mounted beside the window. Priya holds ticket 0, Marcus holds ticket 1, and Wen holds ticket 2. A whiteboard on the truck reads "Now serving: 0" and "Next ticket: 3". Alt: Three customers holding tickets 0, 1, and 2, with Rosa's whiteboard showing that ticket 0 is being served and ticket 3 is next.]

When Rosa serves Priya, nobody moves and nobody gets a new ticket. Rosa just changes "Now serving" from 0 to 1. When Diego arrives, he takes ticket 3, and Rosa changes "Next ticket" from 3 to 4. Every dequeue changes one number, and every enqueue changes one number. It doesn't matter whether 3 people are waiting or 100,000 people are waiting. The work is the same.

This ticket trick is exactly how we're going to build our faster queue. We'll store our items in a JavaScript object where each key is a ticket number. We'll also keep two numbers around. The first number is called `head`, and it is the ticket number of the item at the front of the line. The second number is called `tail`, and it is the ticket number we'll give the next item that joins.

If we turn all of this into code, below is what our `Queue` class looks like:

```javascript
class Queue {
  constructor() {
    this.items = {};
    this.head = 0;
    this.tail = 0;
  }

  enqueue(item) {
    this.items[this.tail] = item;
    this.tail++;
  }

  dequeue() {
    if (this.isEmpty()) {
      return undefined;
    }

    const item = this.items[this.head];
    delete this.items[this.head];
    this.head++;

    return item;
  }

  peek() {
    return this.items[this.head];
  }

  get length() {
    return this.tail - this.head;
  }

  isEmpty() {
    return this.length === 0;
  }
}
```

Let's walk through what each part does.

In the `constructor`, we create an empty object called `items` to hold everybody in line. We also set `head` and `tail` to 0. Because `head` and `tail` start out equal, our queue starts out empty.

The `enqueue` method takes one argument, which is the item we want to add. We store that item in `items` using the current value of `tail` as its key, and then we bump `tail` up by one so the next item gets the next ticket number. This is Rosa's ticket dispenser.

The `dequeue` method first checks whether the queue is empty. If it is, there's nobody to serve, so we return `undefined`. Otherwise, we grab the item stored at `head`, remove it from our `items` object with `delete`, and move `head` up by one. Then we return the item we grabbed. This is Rosa changing "Now serving" to the next number.

The `peek` method returns whatever is stored at `head` without changing anything. If the queue is empty, there is nothing stored at `head`, so `peek` returns `undefined` as well.

The `length` getter tells us how many items are waiting by subtracting `head` from `tail`. If Rosa is serving ticket 1 and the next ticket is 4, then tickets 1, 2, and 3 are still waiting, and 4 minus 1 is **3**. Lastly, `isEmpty` returns `true` when `length` is 0.

The detail to keep in mind, and this is a HUGE detail, is that none of these methods loop over the items. None of them move anything around, either. Each one reads or changes a number or two and stops.

> **Note: Why bother with delete?**
> If we skipped the `delete` line in `dequeue`, our queue would still give back the right answers. The catch is that our `items` object would keep holding on to every item that ever passed through it. Removing served items lets JavaScript reclaim that memory, which matters if our queue runs for a long time.

### Watching head and tail move

To see our class in action, let's replay the lunch rush using our `Queue` and keep an eye on `head` and `tail` as we go. After Priya, Marcus, and Wen are enqueued, our queue looks like this:

[Diagram: Three boxes in a row labeled with their keys and values: "0: Priya", "1: Marcus", and "2: Wen". A blue arrow labeled "head = 0" points down at the Priya box. An orange arrow labeled "tail = 3" points down at an empty dashed box to the right of Wen labeled "3". Alt: The queue holds Priya at key 0, Marcus at key 1, and Wen at key 2, with head pointing at 0 and tail pointing at the empty slot 3.]

When we call `dequeue`, we get Priya back. Her box gets deleted and `head` moves to 1. When we then call `enqueue("Diego")`, Diego is stored at key 3 and `tail` moves to 4:

[Diagram: Same layout as before. The "0: Priya" box is now drawn as an empty, faded outline. Boxes "1: Marcus", "2: Wen", and a newly highlighted "3: Diego" are filled in. The blue "head" arrow now reads "head = 1" and points at Marcus. The orange "tail" arrow now reads "tail = 4" and points at an empty dashed box labeled "4". Alt: After one dequeue and one enqueue, head points at Marcus at key 1, Diego sits at key 3, and tail points at the empty slot 4.]

Look at Marcus and Wen in both diagrams. They have the same keys they started with. Nobody moved. The only things that changed were Priya's box going away, Diego's box showing up, and our two numbers going up by one.

### Try it out

Paste our `Queue` class into your browser's developer console (or a file you run with Node), and then run the following code:

```javascript
const line = new Queue();

line.enqueue("Priya");
line.enqueue("Marcus");
line.enqueue("Wen");

console.log(line.peek());    // Priya
console.log(line.dequeue()); // Priya
console.log(line.dequeue()); // Marcus

line.enqueue("Diego");

console.log(line.length);    // 2
console.log(line.dequeue()); // Wen
console.log(line.dequeue()); // Diego
console.log(line.dequeue()); // undefined
console.log(line.isEmpty()); // true
```

Notice the order our customers come out in. Priya, Marcus, Wen, and then Diego. That's the exact order they joined the line, even though Diego joined after we had already served two people. Once the line is empty, `dequeue` gives us `undefined` instead of throwing an error.

> **Note: Will head and tail ever run out?**
> Our `head` and `tail` values only ever go up. JavaScript numbers can count exactly up to `Number.MAX_SAFE_INTEGER`, which is 9,007,199,254,740,991. If our queue handled a million dequeues every second without a break, it would take about 285 years to get there. Rosa's truck will be fine.

## How fast is each version?

Now that we've felt the difference between shuffling everybody forward and just updating a number, we can put some formal labels on it. Computer scientists describe this kind of thing using Big-O notation. When an operation is **O(1)** (aka constant time), it does the same amount of work no matter how many items are in our queue. When an operation is **O(n)** (aka linear time), the work grows along with the number of items, which we call n.

Here is how our two queues compare:

| Operation | Array with push and shift | Our Queue class |
| --- | --- | --- |
| enqueue | O(1) on average | O(1) |
| dequeue | O(n) | O(1) |
| peek | O(1) | O(1) |
| length | O(1) | O(1) |

The only row that differs is dequeue, and that row is the reason our `Queue` class exists. With the array version, every `shift` has to move every remaining item down by one. With our class, every `dequeue` changes one number and deletes one key.

The "on average" next to the array's enqueue is there because arrays occasionally need to grow their internal storage when we push. Most pushes are quick, and the occasional slow one is rare enough that it averages out.

This doesn't mean you should never use an array as a queue, though. If your line will only ever hold a few dozen items, the array version is shorter, easier to read, and plenty fast. I'd reach for it first. The `Queue` class earns its keep when the line can get long, or when we're enqueuing and dequeuing inside code that runs over and over again.

Our class also has some limits that are worth being honest about. We can't easily look at the item in the middle of the line, and we can't loop over the whole queue without writing more code. Both of those are by design, since a queue only cares about its two ends, but they can be a bit annoying when we're trying to debug what's sitting in our line. Another popular way to build a fast queue is with a linked list, where each item points to the item behind it. That version is also O(1) for enqueue and dequeue, and it's a great follow-up exercise once you've read about linked lists.

## Where queues show up

Once you know what a queue looks like, you'll start spotting them all over the place. Any time things need to be handled in the order they arrived, there's a good chance a queue is involved.

A printer is a classic example. If Priya, Marcus, and Wen all hit Print at roughly the same time, the printer doesn't mix their pages together. Each print job waits in a queue, and the printer works through the jobs in the order they arrived.

JavaScript itself is another example, and this one is right under our noses. When we use `setTimeout`, our callback doesn't run right away. It gets placed in a queue (usually called the task queue) and waits there until the code that is currently running finishes. Take a look at the following code:

```javascript
setTimeout(() => console.log("first"), 0);
setTimeout(() => console.log("second"), 0);

console.log("third");
```

If you run this, you'll see `third`, then `first`, then `second`. Even with a delay of 0, both callbacks have to wait in line behind the code that is already running. Once that code is done, the callbacks come out of the queue in the same order they went in:

[Diagram: On the left, a box labeled "Currently running" containing the line console.log("third"). On the right, a horizontal queue labeled "Task queue" holding two boxes, "callback: first" at the front and "callback: second" behind it. A curved arrow goes from the front of the task queue back into the "Currently running" box, labeled "runs next, once the current code finishes". Alt: The two setTimeout callbacks wait in the task queue in order while the current code finishes, and then the first callback runs before the second.]

Queues also show up at the heart of some well-known algorithms. Breadth-first search, which is a way of exploring a graph or a grid one ring at a time, uses a queue to keep track of which places it needs to visit next. Because the places discovered first are visited first, the search spreads out evenly instead of racing down one path. That's a big topic on its own, and it deserves a tutorial of its own.

Lastly, queues are handy whenever we have more work than we can do at once. If someone drags 500 photos into an upload page, we probably don't want to upload all 500 at the same time. Instead, we can enqueue every photo, upload a few at a time, and dequeue the next photo whenever an upload finishes. The photos still go up in the order they were added.

## Conclusion

We started this article with something we've all done, which is standing in a line and waiting our turn. What we learned is that this everyday behavior is a real data structure called a queue. Items go in at the back, items come out at the front, and the first item in is always the first item out. Along with those rules came a small set of operations: enqueue, dequeue, peek, and checking the length.

We then built a queue in JavaScript two different ways. The array version using `push` and `shift` is quick to write, and it works great for short lines. Its weakness is that every `shift` moves every remaining item, so dequeuing gets slower as the line gets longer. Our `Queue` class fixed that by borrowing Rosa's ticket dispenser. Instead of moving items around, we gave each item a number and kept track of the front and back of the line with `head` and `tail`. What makes this work so well is that adding or removing an item only ever changes a number or two, so our queue stays fast whether 3 people are waiting or 100,000 are.

There's one thing our queue can't do, and that's let anybody skip ahead. Sometimes that's exactly what we want. In a hospital emergency room, the patient with the most serious injury gets seen first, even if they arrived last. That calls for a variation known as a priority queue, and that is something we will explore in a future tutorial!
