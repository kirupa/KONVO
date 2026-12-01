# Linked Lists

Arrays are usually the first data structure we reach for. They are built right into JavaScript, and grabbing the item at position 500 is just as quick as grabbing the item at position 0. The trouble starts when we want to add something to the front of a big array. To make room for one new item, all of the items already in our array have to scoot over by one spot.

In this article, we are going to look at a different way of storing a list of items, one where adding to the front (or even the middle!) doesn't make anybody else move. We'll build one in JavaScript, and we'll figure out when it beats our trusty array and when it doesn't.

Onwards!

## The Trouble with Arrays

Before we look at anything new, let's take a closer look at how an array stores our data. Say we have an array with four letters: A, B, C, and D. Behind the scenes, these four letters sit right next to each other in memory:

[Diagram: four boxes side by side in one horizontal strip, labeled A, B, C, and D, with the index numbers 0, 1, 2, and 3 written above each box. The strip sits on a faint background grid labeled "memory" so it is clear the boxes occupy neighboring slots. Alt: an array holding A, B, C, and D in four neighboring memory slots with indexes 0 through 3.]

Because our letters sit side by side, our array can jump straight to any letter when we give it an index position. Asking for the item at index 2 is a quick bit of math (where the array starts, plus two slots over), and we get C back right away. Arrays are really good at this, and it is going to matter when we talk about performance later.

Now, let's say we want to add a new letter, **X**, to the front of our array. There is no empty slot in front of A, so the only way to make room is to move all of the existing letters over by one position:

[Diagram: the same strip of four boxes, now with a fifth empty slot at index 4. Curved arrows show D moving from index 3 to 4, C from 2 to 3, B from 1 to 2, and A from 0 to 1, with small numbers 1 through 4 on the arrows to show the order of the moves. X hovers above index 0, highlighted in orange. Alt: inserting X at the front of the array forces D, C, B, and A to each shift one slot to the right.]

With four letters, this shuffle is no big deal. With tens of thousands of letters, each one of them has to move so that a single new letter can sit at the front. Removing from the front has the same problem in reverse, since everything has to slide back over to close the gap. This is why array methods like `unshift` and `shift` can get slow on large arrays.

Being the newest item at the front of an array is a lot like showing up late to a packed movie and wanting the seat on the end:

[Levity: a packed movie theater row where a latecomer holding a giant tub of popcorn points at the aisle seat, while everyone else in the row is half-standing and grumpily shuffling one seat inward to make room. Alt: a whole row of moviegoers grudgingly moving over one seat so a single latecomer can sit on the end.]

What we want is a way of storing items where adding or removing one item leaves all of the other items alone.

## Following the Clues

If you have ever watched The Amazing Race, you have seen a way to keep things in order without keeping them next to each other. The teams never get a map of the whole race. They tear open an envelope, and the clue inside tells them where to go next. When they arrive, another envelope tells them where to go from there.

We can store our letters the same way. Each letter lives wherever there happens to be free space in memory, and each letter carries a little note that says where the next letter lives:

[Diagram: a memory grid with A, B, C, and D placed in scattered, non-neighboring cells (A near the top left, B near the bottom right, C in the middle, D near the top right). Arrows lead from A to B, from B to C, and from C to D. D has a small "end" flag instead of an arrow. Alt: four letters scattered across memory, each with an arrow pointing to where the next letter lives.]

Since none of our letters need to sit next to each other, there is no shuffling. To put a new letter into the line, we just change which letter points to which.

We bundle each letter and the note about where to go next into a little package called a **node**. Each node we create is going to have two parts:

- A `data` part, which holds the value we care about, like the letter A.
- A `next` part, which holds a reference to the node that comes next.

If we zoom in on a single node, it looks as follows:

[Diagram: a single node drawn as a rectangle split into two halves. The left half is labeled "data" and contains the letter A. The right half is labeled "next" and has an arrow leaving it toward the right edge of the image. Alt: one node with a data section holding A and a next section pointing onward.]

When we chain a bunch of nodes together, with the `next` of one node pointing at the node that follows it, we get a **linked list**. If we straighten out the arrows from our scattered memory picture, our linked list looks like this:

[Diagram: four nodes in a straight horizontal row, A -> B -> C -> D, each drawn with the same data/next split as the single node. The next section of D holds the word null. A small tag labeled "head" points down at A, and a tag labeled "tail" points down at D. Alt: a linked list of A, B, C, and D, with head marking A, tail marking D, and the next of D set to null.]

The first node is known as the **head**, and the last node is known as the **tail**. Our tail has nobody to point to, so the `next` of our D node is set to `null`. That `null` is how we know we have reached the end.

Notice that there are no index positions here. The head is the one node we can always reach right away. In our version, we are also going to keep a reference to the tail, which saves us a long walk whenever we add something to the end.

## Walking the List

Because we can't jump to a position, finding something in a linked list means starting at the head and following the `next` references one node at a time. Let's look for the letter **C**. Our search begins at the head:

[Diagram: the A -> B -> C -> D list with head and tail tags. A pointing-finger marker labeled "current" sits above A, and A is highlighted in yellow. C has a dashed outline labeled "looking for". Alt: the search starts at the head node A, which is marked as current.]

Is A the letter we are looking for? Nope. We follow the `next` of our A node over to B:

[Diagram: the same list, with the "current" finger now above B and B highlighted in yellow. A is faded slightly to show it has already been checked. Alt: the current marker has moved from A to B.]

B isn't a match either, so we follow the `next` of our B node and land on C:

[Diagram: the same list, with the "current" finger above C. C is filled green with a check mark, and A and B are both faded. Alt: the search lands on C and finds a match.]

We found our C node! Hopping from node to node like this is called **traversing** the list. We keep hopping until we find the value we want or land on a node whose `next` is `null`, which tells us the value isn't in our list. If our list has 10,000 nodes and the value we are looking for happens to be sitting in the very last node, we are going to visit all 10,000 nodes before we find it.

## Adding a Node

We'll start with the case that gave our array so much trouble. We want to add a node with the letter **X** to the front of our list. First, we create our X node and point the `next` of X at the current head, which is A:

[Diagram: the A -> B -> C -> D list with the head tag on A. A new X node sits above and to the left of A, outlined in orange, with an arrow from the next section of X down to A. Alt: a new X node is created, and its next points to A.]

Next, we move the head tag over to X:

[Diagram: five nodes now in a row, X -> A -> B -> C -> D. The head tag has moved from A to X, and X is still outlined in orange. The tail tag stays on D. Alt: the head now points at X, which links to A.]

That's it! No other node moved. Whether our list has four nodes or four million, adding to the front takes the same two steps.

Adding to the end is just as quick because we kept a reference to the tail. To add **Z**, we point the `next` of our current tail (D) at a new Z node, and we move the tail tag over to Z:

[Diagram: X -> A -> B -> C -> D -> Z in a row. The next section of D, which used to say null, now has an arrow to a new orange Z node. The tail tag has moved from D to Z, and the next section of Z shows null. Alt: Z is added at the end of the list and becomes the new tail.]

Adding in the middle takes a little more care. Let's add **Y** right behind B. We traverse our list until we land on B. Next, we create our Y node and point the `next` of Y at whatever B is pointing to, which is C:

[Diagram: X -> A -> B -> C -> D -> Z with B marked "current". A new orange Y node floats just below the gap between B and C, with an arrow from the next section of Y up to C. The arrow from B to C is still intact. Alt: Y is created below the list and points to C, while B still points to C too.]

For a brief moment, both B and Y point to C, and that is totally fine. The last step is to point the `next` of B at Y:

[Diagram: X -> A -> B -> Y -> C -> D -> Z, with Y now sitting in the row and still outlined in orange. The arrow from B goes to Y, and the arrow from Y goes to C. Alt: B now links to Y, and Y links to C, placing Y between them.]

We have to do those two steps in that exact order. If we pointed B at Y first, B would forget all about C. Our B node is the one node that knows where C lives, so C, D, and Z would float away like the house in Pixar's Up:

[Levity: three balloons labeled C, D, and Z drifting up into a blue sky on a tangle of strings, while a box labeled B stands on the ground holding a pair of scissors and staring up at them in horror. Alt: the C, D, and Z nodes float away like balloons because B let go of them too early.]

So, we always connect the new node to the rest of the list first, and we change the node in front of the new node last.

## Removing a Node

Removing a node is all about getting the arrows to skip over the node we no longer want. Let's remove **C**. We traverse our list, but we stop on the node right before C, which is Y. From there, we take the `next` of Y and point it at whatever C points to, which is D:

[Diagram: X -> A -> B -> Y -> C -> D -> Z with Y marked "current". The arrow from Y now curves over the top of C and lands on D. C is grayed out with a dashed outline, and the old arrow from C to D is drawn faintly. Alt: the next of Y skips over C and points directly at D.]

Our C node did nothing wrong, but no node in our list points to C anymore. We don't have to delete C ourselves, for the JavaScript garbage collector is going to clean up C at some point. Our list now looks as follows:

[Diagram: X -> A -> B -> Y -> D -> Z in a clean row, with the head tag on X and the tail tag on Z. The next section of Z shows null. Alt: the list after removing C, with six nodes from X to Z.]

Why do we stop on Y instead of on C? The arrow we need to change belongs to Y. Our C node has no arrow pointing backwards, so if we stopped on C, we would have no way of getting back to Y.

There are a few special cases to watch out for:

- If we are removing the head, there is no node before it, so we move the head tag to the second node.
- If we are removing the tail, the node before the tail becomes our new tail.
- If our list has just one node, removing that node sets both the head and the tail to `null`.

That missing backwards arrow is a choice, by the way. A variation called a **doubly linked list** gives each node a `prev` reference along with `next`:

[Diagram: X, A, B, Y, D, and Z in a row, each node drawn with three sections labeled prev, data, and next. Blue arrows on top point forward from each node to the next one, and purple arrows underneath point backward to the previous one. The prev section of X and the next section of Z both show null. Alt: a doubly linked list where each node points to the next node and back to the previous one.]

Doubly linked lists use more memory and have twice as many arrows to keep in sync, but we can walk them backwards and remove from the end quickly. Our version, with just `next`, is called a **singly linked list**, and that is the one we are going to build.

## The Code

By now, we have seen each operation as a handful of arrows getting moved around. Now that the pictures make sense, let's turn those arrows into JavaScript! Below is our singly linked list:

```javascript
class Node {
  constructor(data) {
    this.data = data;
    this.next = null;
  }
}

class LinkedList {
  constructor() {
    this.head = null;
    this.tail = null;
    this.length = 0;
  }

  addFirst(data) {
    const newNode = new Node(data);
    newNode.next = this.head;
    this.head = newNode;

    if (this.tail === null) {
      this.tail = newNode;
    }

    this.length++;
  }

  addLast(data) {
    const newNode = new Node(data);

    if (this.tail === null) {
      this.head = newNode;
      this.tail = newNode;
    } else {
      this.tail.next = newNode;
      this.tail = newNode;
    }

    this.length++;
  }

  find(data) {
    let current = this.head;

    while (current !== null) {
      if (current.data === data) {
        return current;
      }
      current = current.next;
    }

    return null;
  }

  insertAfter(targetData, data) {
    const target = this.find(targetData);

    if (target === null) {
      return false;
    }

    const newNode = new Node(data);
    newNode.next = target.next;
    target.next = newNode;

    if (target === this.tail) {
      this.tail = newNode;
    }

    this.length++;
    return true;
  }

  remove(data) {
    if (this.head === null) {
      return false;
    }

    if (this.head.data === data) {
      this.head = this.head.next;

      if (this.head === null) {
        this.tail = null;
      }

      this.length--;
      return true;
    }

    let previous = this.head;

    while (previous.next !== null) {
      if (previous.next.data === data) {
        const removed = previous.next;
        previous.next = removed.next;

        if (removed === this.tail) {
          this.tail = previous;
        }

        this.length--;
        return true;
      }
      previous = previous.next;
    }

    return false;
  }

  toString() {
    const values = [];
    let current = this.head;

    while (current !== null) {
      values.push(current.data);
      current = current.next;
    }

    return values.join(" -> ");
  }
}
```

Our `Node` class is the code version of our two-part box, and `next` starts out as `null` because a new node isn't pointing at anything yet. Our `LinkedList` class keeps track of the `head`, the `tail`, and a `length`, so we never have to walk the whole list just to count our nodes.

Inside `addFirst`, these two lines are the same two steps from our X walkthrough:

```javascript
newNode.next = this.head;
this.head = newNode;
```

The first line points our new node at the current head. The second line moves the head tag over to the new node.

Over in `insertAfter`, our balloon lesson shows up again:

```javascript
newNode.next = target.next;
target.next = newNode;
```

If we swapped these two lines, `target.next` would already be our new node by the time we read `target.next` on the second line, so our new node would end up pointing at itself and the rest of our list would be gone for good.

The `remove` method uses our stop-before trick from earlier. We keep a variable called `previous` and peek one node ahead with `previous.next`, so we are always standing on the node whose arrow needs to change.

Here is our list of letters going through the same changes we made in our diagrams:

```javascript
const letters = new LinkedList();

letters.addLast("A");
letters.addLast("B");
letters.addLast("C");
letters.addLast("D");

letters.addFirst("X");
letters.addLast("Z");
letters.insertAfter("B", "Y");
letters.remove("C");

console.log(letters.toString()); // X -> A -> B -> Y -> D -> Z
console.log(letters.length);     // 6
```

If you paste both snippets into your browser's console, you'll see `X -> A -> B -> Y -> D -> Z` printed out, which matches our final diagram. As an experiment, try calling `letters.remove("Z")` next. Our tail should now be D, and you can confirm that by logging `letters.tail.data`.

## Linked Lists vs. Arrays

Is a linked list faster than an array? It depends on what we are doing. In Big-O terms, O(1) means the work stays the same no matter how many items we have, and O(n) means the work grows with the number of items:

| Operation | Array | Singly linked list |
| --- | --- | --- |
| Get the item at a position | O(1) | O(n) |
| Add to the front | O(n) | O(1) |
| Add to the end | O(1) most of the time | O(1) with a tail reference |
| Add or remove in the middle | O(n) | O(1) once we are at the spot, O(n) to get there |
| Remove from the front | O(n) | O(1) |
| Remove from the end | O(1) | O(n), since we need the node before the tail |
| Search for a value | O(n) | O(n) |

Our linked list wins at the front of the line, and in the middle once we are standing at the right spot. Our array wins whenever we need an item by position.

There is a catch that the table doesn't show. Computers are ridiculously fast at reading memory that is laid out in a row, and linked list nodes are scattered all over memory, so walking through a linked list tends to be slower in practice than walking through an array of the same size. JavaScript engines also put a lot of work into making arrays fast. For a few hundred items in everyday code, a plain array is almost always the better choice.

A linked list starts to make sense when we are constantly adding and removing items at the ends or in the middle, and we rarely need an item by position. A few examples are:

- A queue, where items join at the back and leave from the front.
- An undo history or a music playlist, where we mostly care about the item right before or right after the current one.
- A hash table, which often keeps a small linked list in each bucket for the keys that land in the same spot.

## Conclusion

Alright, we made it to the end! We started with an array that made a whole row of items scoot over each time we added something to the front. A linked list avoids that by letting each node live wherever there is room and tracking the order with a `next` reference. Adding or removing a node becomes a matter of moving a couple of arrows around, as long as we connect the new node before we let go of the old one. The price we pay is that we can no longer jump to an item by position. If we want the 5,000th node, we are walking past 4,999 other nodes to get there...which is a long walk to fetch one letter.

Honestly, you'll read about linked lists a lot more often than you'll write one by hand in JavaScript, because arrays handle most everyday jobs just fine. The next time you dig into how a queue or a hash table works, keep an eye out for a few nodes in there, pointing at each other and minding their own business. And if anyone asks you to add something to the front of a million-item array, you now know a way to do it without making a million letters change seats.
