# Queues

If you have ever waited in line for tacos, coffee, or a shiny new phone, you already know how a fair line works. Whoever showed up first gets served first. Whoever showed up last stands at the back and waits. Nobody gets to cut ahead, and the person taking orders doesn't randomly point at someone in the middle.

Our computers deal with this exact situation all the time. Keystrokes, print jobs, network requests, and a bunch of the little tasks our browser is juggling all need to be handled in the order they arrived. In this article, we are going to look at how we can store data so that it behaves like a fair line, build one in JavaScript, and figure out when it is the right tool to reach for.

Onwards!

## The Line at the Taco Truck

Let's start with a line we can actually picture. Imagine a taco truck parked outside our office at lunch. When people place an order, they get a ticket with an order number, and they wait in line for their food. Right now, our line looks as follows:

[Diagram: a taco truck on the left side with its serving window labeled "Front". Three people stand in a line extending to the right, holding tickets numbered 5, 12, and 3. The person holding 5 is closest to the window, and the right end of the line, behind the person holding 3, is labeled "Back". Alt: three people holding order tickets 5, 12, and 3 wait in line at a taco truck, with order 5 at the front window.]

For this line to feel fair, everyone sticks to the following rules:

- New people always join at the back of the line.
- The truck always serves whoever is standing at the front of the line.

Because of these rules, the first person to join the line is the first person to get their tacos. The person holding order **5** got here before the person holding order **12**, so order 5 will be served before order 12.

Of course, the line at a popular lunch spot can get a little out of hand:

[Levity: a taco truck line that snakes around an entire city block, with the last person in line sitting in a camping chair next to a small tent and a sign that reads "Day 3". Alt: a joke image of a taco line so long that the person at the very back has set up camp.]

When we store data so that it follows these same rules, where new items get added at the back and items get removed from the front, we have a data structure known as a **queue**. The ordering a queue gives us has a shorthand name as well. We call it **first in, first out** (aka **FIFO**), because the first item that goes into our queue is going to be the first item that comes out of it.

## From People to Data

The people and the taco truck are helpful for picturing what is going on, but our code doesn't care about tacos (sadly). What our code cares about are the order numbers. If we take away the people and keep only the values they were holding, our line turns into this:

[Diagram: three square boxes in a horizontal row containing 5, 12, and 3 from left to right. An arrow labeled "Front" points at the 5 box, and an arrow labeled "Back" points at the 3 box. Alt: a queue holding the values 5, 12, and 3, with 5 at the front and 3 at the back.]

This is a queue in its most basic form. We have a **front**, which is where items leave, and we have a **back**, which is where new items arrive. What a queue won't let us do is reach into the middle and grab order 12 directly. We can look at what is at the front, we can add something to the back, and we can remove something from the front. That's it.

## Adding Items to Our Queue

To see how a queue fills up, we are going to start over with a completely empty queue. There is nothing at the front, and there is nothing at the back:

[Diagram: an empty horizontal track with dashed outlines where boxes would go. The "Front" and "Back" arrows both point at the empty track. Alt: an empty queue with no values in it.]

The first order to come in is order **5**. We add order 5 to the back of our queue. Because our queue had nothing else in it, order 5 is also sitting at the front:

[Diagram: the same track with a single box containing 5. Both the "Front" and "Back" arrows point at the 5 box. Alt: a queue holding only the value 5, which is both the front and the back.]

Next, order **12** arrives. Order 12 goes right behind order 5, and this makes order 12 the new back of our queue:

[Diagram: the same track with boxes 5 and 12. The 12 box is highlighted as newly added. "Front" points at 5 and "Back" points at 12. Alt: a queue holding 5 and 12, with 12 newly added at the back.]

The last order for now is order **3**. Order 3 gets added to the back too, right behind order 12:

[Diagram: the same track with boxes 5, 12, and 3. The 3 box is highlighted as newly added. "Front" points at 5 and "Back" points at 3. Alt: a queue holding 5, 12, and 3, with 3 newly added at the back.]

Notice that order 5 has been sitting at the front since the very beginning, and all of the activity happened at the back. Adding an item to the back of a queue is called **enqueue**. (It's a strange-looking word, but I promise it gets less weird the more times we type it.)

## Removing Items From Our Queue

The taco truck is now ready to start serving food. Which order gets served first? The answer is whichever order is at the front, and in our case, that is order 5. We remove order 5 from our queue:

[Diagram: the 5 box lifted up and out of the front of the track with an arrow pointing away from the queue. Boxes 12 and 3 remain on the track. Alt: the value 5 being removed from the front of the queue, leaving 12 and 3 behind.]

Order 5 gets their tacos and walks away happy. With order 5 gone, order **12** is the new front of our queue:

[Diagram: the track with boxes 12 and 3. "Front" points at 12 and "Back" points at 3. Alt: a queue holding 12 and 3, with 12 now at the front.]

Removing the item at the front of a queue is called **dequeue**. This means that our two main operations work on opposite ends. Enqueue deals with the back of our queue, and dequeue deals with the front.

We'll go a little faster now. While order 12 is waiting at the front, a brand new order, **9**, shows up. We enqueue order 9 at the back:

[Diagram: the track with boxes 12, 3, and 9. The 9 box is highlighted as newly added. "Front" points at 12 and "Back" points at 9. Alt: a queue holding 12, 3, and 9, with 9 newly added at the back.]

When the truck calls out the next number, we dequeue again. Order 12 is at the front, so order 12 is the one that leaves:

[Diagram: the 12 box lifted out of the front of the track with an arrow pointing away. Boxes 3 and 9 remain, with "Front" pointing at 3 and "Back" pointing at 9. Alt: the value 12 being removed from the front, leaving 3 at the front and 9 at the back.]

Our queue now has order 3 at the front and order 9 at the back. Even though we mixed our adds and removes together, orders 5 and 12 left our queue in the exact order they arrived. Order 3 will be served next, and order 9 will be served after that.

## Peeking and Empty Queues

There is one more operation that comes in handy. Sometimes we want to know what is at the front without actually removing it, kinda like the person at the truck glancing at the next ticket while the food is still cooking. This is called **peek**. If we peek at our queue right now, we get back order **3**, and our queue stays exactly as it was:

[Diagram: the track with boxes 3 and 9. A magnifying glass hovers over the 3 box at the front. Nothing has moved. Alt: peeking at the front of the queue shows the value 3 without removing it.]

What happens if we keep dequeuing until there is nothing left? We remove order 3, we remove order 9, and our queue is empty again. If we try to dequeue one more time, there is nothing at the front for us to hand back:

[Levity: the person at the taco truck window leaning out and yelling "Next!" at a completely empty sidewalk, while a single tumbleweed rolls past. Alt: a joke image of a taco truck calling the next order when nobody is waiting in line.]

A queue has to decide what to do in this situation. Some implementations throw an error, and others return a special value. For our JavaScript version, we are going to return `undefined`, which is a polite way of saying that nobody is in line.

## Building a Queue in JavaScript

So far, we have walked through all of the behavior a queue needs using nothing more than a handful of order numbers. Now that we have a good picture of how all of this behaves, it is time to turn our taco line into real JavaScript code!

The quickest way to build a queue is to lean on an array. Arrays already have a `push` method that adds an item to the end, and they have a `shift` method that removes the item at the start. If we treat the start of our array as the front of our queue and the end of our array as the back, our code will look as follows:

```javascript
class Queue {
  constructor() {
    this.items = [];
  }

  enqueue(item) {
    this.items.push(item);
  }

  dequeue() {
    return this.items.shift();
  }

  peek() {
    return this.items[0];
  }

  get length() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }
}
```

Our `Queue` class stores everything in an array called `items`. The `enqueue` method pushes the new item onto the end of our array, which is the back of our queue. The `dequeue` method calls `shift`, and `shift` removes and returns the first item in our array. When our array is empty, `shift` returns `undefined`, so the empty queue situation from earlier is taken care of for us.

## The Trouble With Shift

This version works, and for a small queue, it is totally fine. There is one detail that makes it a bit meh as our queue grows. Arrays in JavaScript keep their items at numbered positions starting at 0. When we call `shift` to remove the item at position 0, all of the remaining items need to slide down by one position to fill the gap. If our queue is holding orders 5, 12, and 3, dequeuing order 5 looks like this:

[Diagram: two rows of array slots labeled with positions 0, 1, and 2. The top row "Before shift" holds 5, 12, and 3. The bottom row "After shift" holds 12 at position 0 and 3 at position 1, with curved arrows showing 12 moving from position 1 to 0 and 3 moving from position 2 to 1. The 5 is crossed out and drawn leaving the array. Alt: calling shift removes 5 and moves each remaining value one position to the left.]

For our tiny queue, that is two items moving over. For a queue holding 100,000 orders, that is 99,999 items moving over each time we dequeue. JavaScript engines have some clever tricks that can soften this for certain arrays, but in the general case, `shift` is going to take longer and longer the more items our queue holds. Our `push` calls don't have this problem, because adding something to the end of an array doesn't disturb the items already there.

## A Faster Queue

What if, instead of moving all of our items over, we just kept track of where the front is? We can store our items in an object and use a counter called `head` to remember the position of the front. We will use a second counter called `tail` to remember where the next item at the back is going to go. When we enqueue, we'll put the new item at the `tail` position and bump `tail` up by one. When we dequeue, we'll grab the item at the `head` position, delete it, and bump `head` up by one:

[Diagram: four slots in a row labeled with positions 0, 1, 2, and 3. Slot 0 is empty with a faded outline of where 5 used to be. Slot 1 holds 12, slot 2 holds 3, and slot 3 is empty. An arrow labeled "head" points at slot 1, and an arrow labeled "tail" points at slot 3. Alt: an object-based queue where head points at the 12 in position 1 and tail points at the empty position 3, with no values moved.]

Nothing slides anywhere. Order 12 and order 3 stay exactly where they are, and the one thing that changes is the number stored in `head`. The full version of our queue built this way is as follows:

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

The interesting code lives in `dequeue`. If our queue is empty, we return `undefined` right away. Otherwise, we save the item at `this.head` and delete it from our object, so our queue doesn't hang on to orders that have already been served. Next, we move `head` forward and return the item we saved. Because `tail` sits one past our last item and `head` sits on our first item, the number of items in our queue is simply `tail - head`.

To see our faster queue in action, paste the class into your browser's developer console along with the following lines:

```javascript
let orders = new Queue();

orders.enqueue(5);
orders.enqueue(12);
orders.enqueue(3);

console.log(orders.dequeue()); // 5

orders.enqueue(9);

console.log(orders.dequeue()); // 12
console.log(orders.peek()); // 3
console.log(orders.length); // 2
```

You should see 5, 12, 3, and 2 show up in the console. This is the same sequence of orders we walked through earlier with our diagrams!

## How Fast Is a Queue?

With our head and tail version, enqueue, dequeue, and peek each do the same small amount of work no matter how many items are in our queue. In Big-O terms, all of them run in **O(1)** time (aka constant time). Searching for a specific item is slower, since we have to go through our items one at a time. Here is how our two versions compare:

| Operation | Array with `shift` | Head and tail |
| --- | --- | --- |
| Enqueue | O(1) on average | O(1) |
| Dequeue | O(n) | O(1) |
| Peek | O(1) | O(1) |
| Search | O(n) | O(n) |

If your queue will never hold more than a few dozen items, the array version is easier to read and perfectly fine. If your queue might hold thousands of items, the head and tail version will save you a lot of unnecessary work.

## Where Queues Show Up

Now that we know what a queue looks like, we will start spotting queues in a lot of places:

- Your browser keeps a queue of tasks, such as click events and timer callbacks, and the JavaScript event loop picks them up one at a time in the order they arrived.
- A printer works through print jobs from a queue, so the document you sent first is the one that comes out first.
- Breadth-first search uses a queue to explore a graph one ring of neighbors at a time.

The browser example is the one we run into the most as JavaScript developers, and a simplified version of it looks as follows:

[Diagram: on the left, three event icons labeled "click", "timer", and "click" being added to the back of a horizontal queue. On the right, an arrow from the front of the queue leads into a circle labeled "Event loop", which hands the first task to a box labeled "Run JavaScript". Alt: browser tasks wait in a queue, and the event loop takes them from the front and runs them in arrival order.]

When we click a button twice and a timer fires in between, our browser doesn't run those three bits of code in a random order. They wait their turn, just like the orders at our taco truck.

## Conclusion

Alright, we covered a lot of ground here! A queue is a way of storing data that works just like a line of people waiting for food. New items get added at the back with enqueue, items get removed from the front with dequeue, and peek lets us look at the front without changing anything. Because the first item in is always the first item out, a queue is the right tool whenever we need to handle things in the exact order they arrived:

[Diagram: a final summary picture of the queue holding 3 and 9. An arrow labeled "enqueue" points into the back next to 9, an arrow labeled "dequeue" points out of the front next to 3, and a small magnifying glass labeled "peek" hovers over 3. Alt: a summary of a queue showing enqueue at the back, dequeue at the front, and peek looking at the front item.]

For small queues, an array with `push` and `shift` is quick and easy. For bigger queues, keeping track of a `head` and a `tail` keeps all of our main operations at O(1). The one thing a queue is really strict about is order. If the taco truck owner's mom shows up and needs to skip straight to the front, a plain queue can't help us...and that is a job for a priority queue, which serves items by importance instead of arrival time.

And with that, you are free to go stand in line for tacos with a whole new appreciation for what is going on. Just don't try to dequeue the person standing in front of you.
