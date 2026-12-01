# Heaps

A lot of problems only ever care about one item, and that item is whatever happens to be the most important one right now. An emergency room wants the patient in the worst shape. A game wants the next event that is scheduled to fire. A support team wants the ticket that is on fire (sometimes literally, if the ticket is about the server room). What makes this tricky is that new items keep showing up the whole time, so the most important item keeps changing.

We could keep everything perfectly sorted, and that would get us our answer. As it turns out, perfect sorting is more work than this problem needs. In this tutorial, we'll look at a data structure that gives us the most important item instantly, lets us add new items quickly, and gets away with being only partly sorted. We'll walk through how it works visually first, and then we'll build one in JavaScript.

Onwards!

## Meet Mabel and her tickets

Mabel runs the support desk for a small web hosting company. Every ticket that comes in gets a severity number from 1 to 100. A typo on an invoice might be a 10. A customer's site being down is a 90. Whenever Mabel finishes a ticket, she grabs the one with the highest severity and works on that next.

Here is what Mabel's queue looks like at the start of a quiet Tuesday morning:

[Diagram: eight paper tickets scattered loosely on a desk, each with a large severity number printed on it: 90, 70, 80, 40, 60, 50, 20, 10. A small cartoon of Mabel with a coffee mug sits to the side. No ordering is implied by the layout. Alt: eight support tickets with severity numbers 90, 70, 80, 40, 60, 50, 20, and 10 lying in a loose pile on Mabel's desk.]

Throughout the day, Mabel does the same few things over and over:

1. She **adds** a ticket whenever a new one arrives.
2. She **peeks** at the highest-severity ticket to see what's coming up next.
3. She **removes** the highest-severity ticket when she is ready to work on it.

That's it. She never asks for the fourth most severe ticket. She never asks for the tickets in order from start to finish. She only ever cares about the top one, and she needs to find the new top one quickly after the old one leaves.

Before we look at the real solution, think about how you might store Mabel's tickets in code. You know arrays really well. What would you do with one here?

## Trying the obvious approaches

The first idea most of us reach for is to throw every ticket into a plain array in whatever order it arrives:

[Diagram: a horizontal array of eight boxes labeled with indexes 0 through 7, holding 90, 70, 80, 40, 60, 50, 20, 10 in that order. A magnifying glass slides along the boxes from left to right, with an arrow labeled "check every ticket" spanning the whole array. Alt: an unsorted array of eight tickets where finding the highest one means scanning every box.]

Adding a ticket is great here. We call `push` and we're done. Finding the highest-severity ticket is the problem. Because the array has no order at all, the only way to know which ticket is the biggest is to look at every single one. With eight tickets, that's no big deal. After a bad outage, when Mabel has 50,000 tickets piled up, every grab means looking through all 50,000 of them.

So, what if we keep the array sorted instead? If we sort it from lowest to highest, the most severe ticket always sits at the very end:

[Diagram: a horizontal array of eight boxes sorted ascending: 10, 20, 40, 50, 60, 70, 80, 90. A new ticket labeled 55 hovers above the array between 50 and 60. Arrows show 60, 70, 80, and 90 each sliding one box to the right to make room. Alt: inserting 55 into a sorted array forces every larger ticket to shift one slot to the right.]

Peeking and removing are now ridiculously fast. The top ticket is always the last item, so `pop` gets it for us. Adding a ticket is where the pain moved to. When a 55 shows up, it has to go between the 50 and the 60, and every ticket after that spot has to scoot over by one to make room. We can use binary search to find the right spot quickly, but the shifting still touches every ticket that comes after it. In the worst case, that's the whole array.

This leaves us with a bit of a meh situation:

| Approach | Add a ticket | Find the top ticket | Remove the top ticket |
| --- | --- | --- | --- |
| Unsorted array | Fast | Slow (check everything) | Slow (check everything) |
| Sorted array | Slow (shift everything) | Fast | Fast |

Each approach is fast at some of the things Mabel does and slow at the rest. The sorted array is interesting, though. It does way more work than Mabel needs, because it keeps every ticket in its exact position. Mabel doesn't care whether the 40 comes before the 50. She only cares about the top. What if we could keep things *just* sorted enough to always know the top ticket, and not one bit more?

## A tree that is only kinda sorted

What we are going to do here is arrange the tickets in a binary tree that follows a couple of rules. The first rule is about order. Every parent has to be greater than or equal to its children. The second rule is about shape. The tree fills up one level at a time, from top to bottom, and each level fills up from left to right with no gaps. Only the bottom level is allowed to be partly empty, and even then, the items on it are packed to the left.

Here is what Mabel's eight tickets look like when they follow both rules:

[Diagram: a binary tree. Level 0: 90. Level 1: 70 (left), 80 (right). Level 2: 40 and 60 under 70; 50 and 20 under 80. Level 3: 10 as the left child of 40, with the remaining level 3 slots drawn as faint dotted empty circles. Every parent-child edge has a small "≥" symbol next to it. Alt: Mabel's eight tickets arranged as a tree where every parent is at least as large as its children and the bottom row fills from the left.]

The 90 sits at the very top. Because every parent is at least as big as its children, and those children are at least as big as their children, the biggest ticket can't be hiding anywhere except the top. That means peeking is instant. We just look at the top of the tree.

Now look at what the tree does *not* promise. The 70 is on the left and the 80 is on the right, and there's no rule about which sibling goes where. The 60 sits on the same level as the 20, even though the 60 is three times bigger. They live in different branches, so nothing ever compares them. The tree only makes promises about each parent and its own children. Everything else is a free-for-all.

What feels strange at first is that we have a structure that is sorted from top to bottom along any single path, and almost completely unsorted from side to side:

[Levity: a wildly messy bedroom with clothes on the floor, books piled at odd angles, and a lamp knocked over. On top of the dresser, under a spotlight, sits one perfectly polished trophy labeled "the max." Alt: a messy room where the only tidy thing is the trophy on top, a joke about a structure that only keeps its top item in order.]

A binary tree that follows these two rules has a name, and it's called a **heap**. More specifically, because the largest value sits at the top, this is a **max heap**. If we flip the order rule so that every parent is less than or equal to its children, the smallest value sits at the top, and we get a **min heap**. Everything we learn about one works for the other with the comparisons turned around. For Mabel, we'll stick with a max heap.

> **Note: Not that heap**
> If you've heard about "the heap" in the context of memory, such as objects in JavaScript being allocated on the heap, that is a completely different thing that happens to share the name. The memory heap is a region of memory. The heap we're talking about is the tree with the parent-child ordering rule. It's the same word for two unrelated ideas (naming things is hard!).

## Storing our heap in an array

We've been drawing our heap as a tree, but we rarely build it out of tree nodes with `left` and `right` pointers. The shape rule is what lets us skip all of that. Because the tree fills up level by level, left to right, with no gaps, we can read the items off in that same order and drop them straight into an array:

[Diagram: the same heap tree from before on top, with a small index number in a corner of each node: 90 is 0, 70 is 1, 80 is 2, 40 is 3, 60 is 4, 50 is 5, 20 is 6, 10 is 7. Below it, an array of eight boxes with indexes 0 through 7 holding 90, 70, 80, 40, 60, 50, 20, 10. Colored bands group the array by tree level: index 0 for level 0, indexes 1 and 2 for level 1, indexes 3 to 6 for level 2, and index 7 for level 3. Alt: the heap tree read level by level from left to right lines up with the array 90, 70, 80, 40, 60, 50, 20, 10.]

The root lives at index 0. Its two children come next at indexes 1 and 2. Their four children come after that at indexes 3 through 6, and so on. This layout is consistent enough that we can jump between parents and children with a bit of arithmetic. For an item at position `i`, here is where its relatives live:

```javascript
let parentIndex = Math.floor((i - 1) / 2);
let leftChildIndex = 2 * i + 1;
let rightChildIndex = 2 * i + 2;
```

Let's check this against our heap. The 70 is at index 1. Its left child is at `2 * 1 + 1`, which is index 3, and that's the 40. Its right child is at `2 * 1 + 2`, which is index 4, and that's the 60. Going the other way, the 10 is at index 7. Its parent is at `Math.floor((7 - 1) / 2)`, which is index 3, and that's the 40 again. It all lines up.

This means that our heap is really just an array plus a set of rules about which positions are related. The tree is the picture we draw in our heads to understand what's going on. The array is what we store. The other detail to keep in mind, and this is a HUGE detail, is that this only works because of the shape rule. If the tree had gaps in the middle, the array would have holes in it and our index formulas would point at the wrong items. Every operation we perform from here on out has to leave the tree with no gaps.

## Adding a ticket

At 9:42am, a new ticket comes in. A customer's checkout page is throwing errors, and it gets a severity of **85**. Our job is to add it to the heap without breaking either rule.

### Step 1: Put the new ticket at the end

The shape rule tells us exactly where a new item can go without leaving a gap. It goes in the next open slot on the bottom level, which is also the next open slot at the end of our array. In our case, that's index 8, and it makes the 85 the right child of the 40:

[Diagram: the heap tree with 85 added as the right child of 40 at index 8, drawn in orange to mark it as new. The edge between 40 and 85 is drawn in red with a "✗" because 85 is larger than its parent. The array below reads 90, 70, 80, 40, 60, 50, 20, 10, 85, with index 8 highlighted orange. Alt: the new ticket 85 placed at the end of the heap, where it breaks the order rule because it is larger than its parent 40.]

The shape of our tree is still fine, since there are no gaps. The order rule is broken, though. The 85 is a child of the 40, and 85 is bigger than 40, so the parent is no longer at least as big as its child.

### Step 2: Swap with the parent

To fix this, we swap the 85 with its parent. The 85 moves up to index 3, and the 40 moves down to index 8:

[Diagram: the same tree after the swap. 85 (orange) now sits at index 3 as the left child of 70, with children 10 and 40. The edge between 70 and 85 is now red with a "✗". The array reads 90, 70, 80, 85, 60, 50, 20, 10, 40. Alt: after one swap, 85 sits where 40 used to be and is now larger than its new parent 70.]

The 85 is now happily bigger than both of its new children, the 10 and the 40. That's not a coincidence. The 40 was already bigger than the 10, and the 85 beat the 40, so the 85 beats everything below it. The trouble is that the 85 now has a new parent, the 70, and 85 is bigger than 70 too.

### Step 3: Swap again

We do the same thing one level up. The 85 swaps with the 70:

[Diagram: the tree after the second swap. 85 (orange) is at index 1 as the left child of 90, with children 70 and 60. 70 is now at index 3 with children 10 and 40. The edge between 90 and 85 is drawn in green with a "✓". The array reads 90, 85, 80, 70, 60, 50, 20, 10, 40. Alt: after the second swap, 85 sits directly under 90, and 70 has moved down a level.]

### Step 4: Stop when the parent is bigger

The 85 looks at its parent one more time. The parent is the 90, and 85 is less than 90. Both rules are satisfied everywhere, so we stop:

[Diagram: the final heap after the insert, with all edges drawn in a neutral color and 85 back to the normal node color. Level 0: 90. Level 1: 85, 80. Level 2: 70, 60, 50, 20. Level 3: 10, 40. The array reads 90, 85, 80, 70, 60, 50, 20, 10, 40. Alt: the finished heap after adding 85, with every parent at least as large as its children.]

The process we just went through has a name, and it's called **bubbling up** (also known as sifting up or heapify up). The new item starts at the bottom and keeps swapping with its parent until it either reaches a parent that is bigger than it or it reaches the very top.

What's noteworthy is how little of the heap we touched. The 85 only ever moved along one path, from the bottom of the tree toward the root. The 80, the 50, the 20, and the 60 never moved and were never even looked at. If the new ticket had been a 5 instead, it would have landed under the 40, lost its very first comparison, and stayed right where it was. That would have been one comparison and zero swaps.

## Taking the top ticket

Mabel finishes her coffee and grabs the most severe ticket. That's the 90, and it's sitting right at the top where we expect it. Taking it out is easy. Filling the hole it leaves behind is where things get more interesting.

Think about which slot we're actually allowed to empty. If we leave a hole at the root, the tree has a gap at the very top, and the shape rule is broken. We could try pulling a child up into the hole, then a grandchild up into the hole that child left, and so on down the tree. The problem is that the hole ends up wherever that path happens to end, which is often somewhere in the middle of the bottom row, and that's a gap too. The only slot we can empty without leaving a gap is the very last one.

So, here is what we are going to do. We'll take the last ticket in the heap and move it to the top, even though it's one of the smaller tickets. Yes, we're going to put a small ticket at the very top of a structure whose whole job is to keep the biggest ticket at the top, and we're doing it on purpose:

[Levity: a nervous little ticket labeled "40" sitting on an oversized royal throne, wearing a crown that is far too big and slipping over its eyes. Bigger tickets labeled "85" and "80" stand at the foot of the throne with their arms crossed. Alt: the small 40 ticket nervously sitting on the throne at the top of the heap while larger tickets glare at it.]

### Step 1: Move the last ticket to the top

We remove the 90 and hand it to Mabel. Then we take the 40 from the end of the array (index 8) and put it at index 0:

[Diagram: the heap tree with 40 at the root, drawn in orange. Level 1: 85, 80. Level 2: 70, 60, 50, 20. Level 3: 10 under 70. A ghosted 90 floats off to the side with an arrow pointing to Mabel. The edges from 40 to 85 and from 40 to 80 are both red with a "✗". The array reads 40, 85, 80, 70, 60, 50, 20, 10. Alt: after removing 90, the last ticket 40 is moved to the root, where it is smaller than both of its children.]

The shape is perfect again, since the array went from nine items to eight with no gaps. The order is a mess at the top, though. The 40 is smaller than both of its children.

### Step 2: Swap with the larger child

When we bubbled up, there was only one parent to compare against. Going down, there are two children, and we have to pick one. The rule is that we always swap with the **larger** child. Do you know why?

Imagine we picked the 80 instead. The 80 would move up to the root, and its new children would be the 40 and the 85. The 80 would be sitting on top of an 85, and we'd have broken the order rule in a brand new place:

[Diagram: a side-by-side comparison. Left panel, labeled "Swap with 80": 80 at the root with children 85 and 40; the edge from 80 to 85 is red with a "✗" and the panel has a large red X over it. Right panel, labeled "Swap with 85": 85 at the root with children 40 and 80; the edge from 85 to 80 is green with a "✓", and the edge from 85 down to 40 is green too. Alt: swapping with the smaller child puts 80 above 85 and breaks the order rule, while swapping with the larger child keeps the top correct.]

If we pick the 85, then the 85 becomes the parent of both the 40 and the 80. Since 85 was the larger of the two children, it's bigger than the 80 already, and it's definitely bigger than the 40. The top of the tree is correct again, and only the 40 still needs fixing.

Here is our heap after swapping the 40 with the 85:

[Diagram: the heap tree with 85 at the root. Level 1: 40 (orange) on the left, 80 on the right. Level 2: 70 and 60 under 40; 50 and 20 under 80. Level 3: 10 under 70. The edges from 40 to 70 and from 40 to 60 are red with a "✗". The array reads 85, 40, 80, 70, 60, 50, 20, 10. Alt: after the first swap, 85 is at the root and 40 has moved down to index 1, where it is still smaller than its children 70 and 60.]

### Step 3: Keep going down

The 40 is at index 1 now, and its children are the 70 and the 60. The 40 is smaller than both, and the larger of the two is the 70, so we swap the 40 with the 70:

[Diagram: the heap tree with 85 at the root. Level 1: 70, 80. Level 2: 40 (orange) and 60 under 70; 50 and 20 under 80. Level 3: 10 under 40. The edge from 40 to 10 is green with a "✓". The array reads 85, 70, 80, 40, 60, 50, 20, 10. Alt: after the second swap, 40 sits at index 3 above the 10.]

### Step 4: Stop when both children are smaller

The 40 is at index 3. Its left child is at index 7, and that's the 10. Its right child would be at index 8, but our array only has eight items now (indexes 0 through 7), so there is no right child. The 40 is bigger than the 10, so we stop:

[Diagram: the final heap after the removal, all edges in a neutral color. Level 0: 85. Level 1: 70, 80. Level 2: 40, 60, 50, 20. Level 3: 10. The array reads 85, 70, 80, 40, 60, 50, 20, 10. Alt: the finished heap after removing 90, with 85 now at the top.]

This process is called **bubbling down** (also known as sifting down or heapify down). The item at the top keeps swapping with its larger child until both of its children are smaller than it or it runs out of children.

Mabel's next ticket is the 85, and it's sitting right at the top, ready to go. Just like with adding, we only touched a single path through the tree. The 80, the 50, and the 20 sat this whole thing out.

## The code

What we just did was walk two tickets through the heap by hand. We bubbled the 85 up from the bottom when it arrived, and we bubbled the 40 down from the top after Mabel took the 90. Pretty neat, right? Now that we've seen how adding and removing work visually, it is time to go one level deeper and look at the code that brings all of this to life!

Here is a full implementation of a max heap:

```javascript
class MaxHeap {
  constructor() {
    this.items = [];
  }

  get size() {
    return this.items.length;
  }

  peek() {
    return this.items[0];
  }

  insert(value) {
    this.items.push(value);
    this.#bubbleUp(this.items.length - 1);
  }

  remove() {
    if (this.items.length === 0) {
      return undefined;
    }

    const top = this.items[0];
    const last = this.items.pop();

    if (this.items.length > 0) {
      this.items[0] = last;
      this.#bubbleDown(0);
    }

    return top;
  }

  #bubbleUp(index) {
    while (index > 0) {
      const parentIndex = Math.floor((index - 1) / 2);

      if (!this.#isHigher(index, parentIndex)) {
        break;
      }

      this.#swap(index, parentIndex);
      index = parentIndex;
    }
  }

  #bubbleDown(index) {
    const length = this.items.length;

    while (true) {
      const leftIndex = 2 * index + 1;
      const rightIndex = 2 * index + 2;
      let highest = index;

      if (leftIndex < length && this.#isHigher(leftIndex, highest)) {
        highest = leftIndex;
      }

      if (rightIndex < length && this.#isHigher(rightIndex, highest)) {
        highest = rightIndex;
      }

      if (highest === index) {
        break;
      }

      this.#swap(index, highest);
      index = highest;
    }
  }

  #isHigher(i, j) {
    return this.items[i] > this.items[j];
  }

  #swap(i, j) {
    [this.items[i], this.items[j]] = [this.items[j], this.items[i]];
  }
}
```

The methods that start with `#` are private methods. They're our internal helpers, and code outside the class can't call them. Everything else is what Mabel's support app would use.

Let's walk through the parts that map to what we did by hand.

### Adding

The `insert` method does exactly what our first step did. It pushes the new value onto the end of the array, which is the next open slot on the bottom level, and then hands that position to `#bubbleUp`.

Inside `#bubbleUp`, we loop as long as we aren't at the root. Each time through, we use our parent formula to find the parent's index. If our item isn't higher than its parent, we're done and we `break` out of the loop. Otherwise, we swap the two, update `index` to point at the parent's old position (which is where our item now lives), and go around again. This is the same "compare with parent, swap, repeat" dance the 85 did.

Notice that `#isHigher` uses `>` instead of `>=`. If a new ticket has the same severity as its parent, we leave it where it is. Swapping equal values wouldn't break anything, but it would be wasted work.

### Removing

The `remove` method starts by handling an empty heap, where there's nothing to give back. Otherwise, it saves the top item, which is the item we'll return, and pops the last item off the end of the array.

The next part is a little subtle. If the heap had only one item, then the top item and the last item are the same ticket, and after the `pop` the array is empty. There's nothing left to fix, so we skip straight to returning. If there are still items left, we put the popped item at index 0 and call `#bubbleDown`.

Inside `#bubbleDown`, we figure out where our item's two children live. We start by assuming our item is the highest of the three (`highest = index`), and then we check each child. The `leftIndex < length` and `rightIndex < length` checks are how we handle the case we hit with the 40 at index 3, where the right child's index pointed past the end of the array. If either child is higher, `highest` points at it. When both children are checked, `highest` is the index of the larger child, unless our item beat them both. If our item beat them both, we stop. Otherwise we swap with that larger child and keep going.

### Trying it out

Let's recreate Mabel's morning:

```javascript
const tickets = new MaxHeap();

[90, 70, 80, 40, 60, 50, 20, 10].forEach((severity) => {
  tickets.insert(severity);
});

console.log(tickets.items);
// [90, 70, 80, 40, 60, 50, 20, 10]

tickets.insert(85);
console.log(tickets.items);
// [90, 85, 80, 70, 60, 50, 20, 10, 40]

console.log(tickets.remove());
// 90

console.log(tickets.items);
// [85, 70, 80, 40, 60, 50, 20, 10]
```

Paste this into your browser's console or a Node file and run it. You'll see the exact arrays from our walkthrough. After inserting the 85, the 40 is sitting at index 8 and the 85 is at index 1. After the removal, the 85 has taken over index 0.

Now, try this right after the code above:

```javascript
const order = [];

while (tickets.size > 0) {
  order.push(tickets.remove());
}

console.log(order);
// [85, 80, 70, 60, 50, 40, 20, 10]
```

Even though the heap's array never looked sorted at any point, removing the top over and over hands us the tickets in perfectly descending order. Keep that in the back of your mind, because we'll come back to it in a little bit.

## Heaps with real tickets

Mabel doesn't work on bare numbers. Her tickets are objects with an id, a customer name, a description, and a severity. Our heap only compares items in one place, which is the `#isHigher` helper, so supporting objects comes down to letting whoever creates the heap decide what "higher" means.

Here are the only parts of our class that change:

```javascript
class Heap {
  #compare;

  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.#compare = compare;
  }

  // ...size, peek, insert, remove, #bubbleUp, #bubbleDown,
  // and #swap stay exactly the same...

  #isHigher(i, j) {
    return this.#compare(this.items[i], this.items[j]) > 0;
  }
}
```

The `compare` function takes two items and returns a positive number when the first item belongs closer to the top. The default of `(a, b) => a - b` gives us the same max heap of numbers we had before. For Mabel's tickets, we compare the severities:

```javascript
const queue = new Heap((a, b) => a.severity - b.severity);

queue.insert({ id: 4411, customer: "Pickle Barn", severity: 40 });
queue.insert({ id: 4412, customer: "Orbit Yoga", severity: 90 });
queue.insert({ id: 4413, customer: "Dusty's Records", severity: 85 });

console.log(queue.remove().customer);
// "Orbit Yoga"
```

If we pass `(a, b) => b - a` instead, the smaller value counts as "higher," and our class becomes a min heap. We didn't have to touch any of the bubbling logic to get there.

> **Note: Ties come out in no particular order**
> Suppose two tickets both have a severity of 70. A heap makes no promise about which one comes out first, so the ticket that arrived later can jump ahead of the one that has been waiting longer. That is a real problem for Mabel, since customers notice. A common fix is to have the compare function break ties with the arrival time, so equal severities fall back to oldest-first.

## How fast is this?

We've seen that adding and removing only ever move an item along one path between the top and the bottom of the tree. So, the real question is how long that path can get.

Because of the shape rule, a heap is always as short and wide as a binary tree can possibly be. Every level holds twice as many items as the level above it:

[Diagram: a tall, narrow triangle representing a heap with labeled levels on the left. Level 0: 1 item. Level 1: 2 items. Level 2: 4 items. Level 3: 8 items. Then a "..." gap, then Level 19: 524,288 items. A single highlighted path runs from the root to one leaf at the bottom, labeled "the longest trip an item ever takes." A running total on the right reads "Levels 0 to 19 together: 1,048,575 items." Alt: each level of a heap doubles in size, so a heap of about a million items is only 20 levels tall.]

With Mabel's eight tickets, the deepest ticket was only three swaps from the top. If her heap held a million tickets, it would only be 20 levels deep. That means a new ticket bubbles up at most 19 times, and a ticket moved to the top bubbles down at most 19 times, comparing against two children at each level. Compare that to checking all one million tickets with the unsorted array, or shifting up to a million tickets with the sorted array.

In more formal terms, the height of a heap grows with the logarithm of the number of items, so adding and removing are **O(log n)** operations. Peeking is **O(1)**, since the top item is always at index 0. Here is our table from earlier with heaps added to it:

| Approach | Add a ticket | Find the top ticket | Remove the top ticket |
| --- | --- | --- | --- |
| Unsorted array | O(1) | O(n) | O(n) |
| Sorted array | O(n) | O(1) | O(1) |
| Heap | O(log n) | O(1) | O(log n) |

The heap doesn't win every column. It gives up a little speed on adding compared to the unsorted array, and a little on removing compared to the sorted array. In exchange, nothing it does is ever slow, and for a queue that is constantly being added to and pulled from, that's the tradeoff we want.

There are a few things a heap is genuinely bad at, and it's worth knowing them before you reach for one:

- Finding an arbitrary item is slow. If Mabel asks where ticket #4413 went, the heap can't help her, because its order rule doesn't tell us which branch to search. We have to scan the whole array, which is O(n).
- Getting all of the items in sorted order means removing them one at a time, which costs O(log n) per item.
- JavaScript doesn't come with a heap built in. Java has `PriorityQueue` and Python has its `heapq` module, but in JavaScript we either write our own (like we just did) or pull in a library. It's a bit annoying for something this common.

One more detail. We built Mabel's starting heap by inserting eight tickets one at a time. That works fine, but there is a faster way to turn an existing array into a heap all at once by bubbling items down starting from the bottom of the tree. That technique deserves its own tutorial, so we'll leave it for another day.

## Where heaps show up

By now, you've actually been using a heap to build something with a more general name. A collection where every item has a priority and we always pull out the highest-priority item next is called a **priority queue**. A heap is by far the most common way to build one, which is why you'll often see the two terms used almost interchangeably. Here are some places that pattern shows up.

### Scheduling things by time

Operating systems, game engines, and simulations all have to answer the question of what needs to happen next. If every scheduled event is stored in a min heap keyed by the time it should fire, the next event is always sitting at the top. Adding a new timer is an O(log n) insert, and firing the next one is an O(log n) remove.

### Shortest paths

Dijkstra's algorithm finds the shortest path through a weighted graph by repeatedly visiting whichever unvisited location is currently the closest to the start. "Repeatedly grab the smallest" is exactly what a min heap is good at, so most implementations of Dijkstra's algorithm keep their candidates in one.

### Finding the top few items

Let's say Mabel's manager wants the three most severe tickets out of everything that came in this month, and there were a bazillion of them. We could sort all of them and take the first three, but there's a neater trick that only ever keeps three tickets around.

What we do is keep a **min heap** that holds at most three tickets. The smallest of our current top three sits at the top of that min heap, and it's the one that's easiest to knock out. For each new ticket, if it's bigger than the ticket on top, we remove the top and insert the new ticket. Here is what that looks like partway through a stream of severities:

[Diagram: on the left, a stream of tickets flowing in from right to left: 35, 90, 12, 70, 85, 40, 99, 60, with the 85 highlighted as the current ticket. On the right, a small min heap holding three tickets, with 35 at the root and 90 and 70 as its children. The incoming 85 is compared against the 35 at the root with a label "85 > 35, so 35 gets bumped." A faded 12 sits in a small "bumped" pile below, since it was knocked out earlier when the 70 arrived. Alt: a min heap holding the top three tickets so far, where each new ticket only gets in by beating the smallest of the current three.]

In code, using our flexible `Heap` class, it looks like this:

```javascript
function topK(values, k) {
  const smallestOnTop = new Heap((a, b) => b - a);

  for (const value of values) {
    if (smallestOnTop.size < k) {
      smallestOnTop.insert(value);
    } else if (value > smallestOnTop.peek()) {
      smallestOnTop.remove();
      smallestOnTop.insert(value);
    }
  }

  return smallestOnTop.items;
}

console.log(topK([35, 90, 12, 70, 85, 40, 99, 60], 3));
// [85, 90, 99]
```

The three tickets come back in whatever order the heap happens to store them in. That's fine when all we care about is which tickets made the cut. The reason this approach is nice is that the heap never holds more than `k` items. Even if the stream has millions of tickets, our memory use stays at three tickets, and each step only costs O(log k).

### Sorting

Remember how removing every ticket from our heap handed them back in perfectly descending order? That observation is the start of a sorting algorithm called **heap sort**. We build a heap out of the array, and then we keep pulling the top item off and placing it at the end of the array. Heap sort runs in O(n log n) time, and the in-place version doesn't need any extra memory beyond the array itself.

## Conclusion

We started with Mabel trying to keep up with a pile of tickets that never stopped growing. A plain array made her look through every ticket each time she needed the next one, and a sorted array made her shuffle tickets around every time a new one arrived. Both approaches were doing the wrong amount of work. The unsorted array did too little to find the top quickly, and the sorted array did way more than Mabel ever needed.

A heap sits right in the middle. In our case, we arranged the tickets in a tree where every parent is at least as big as its children, and we kept that tree packed level by level so it could live in a plain array. What makes this work so well is that both rules can be repaired by walking a single path. A new ticket bubbles up from the bottom until it finds a bigger parent. After the top ticket is taken, the last ticket moves to the root and bubbles down, always swapping with its larger child. Since a heap with a million items is only about 20 levels deep, that path is always short.

Heaps aren't the answer to everything. They're bad at finding a specific item, and they won't hand you everything in order without removing all of it. When the job is "always give me the most important thing next," though, it's hard to do better. In a future tutorial, we'll look at how to turn an entire array into a heap in one go, and how that leads us straight into a full implementation of heap sort!
