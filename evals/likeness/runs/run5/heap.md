# Heaps

A lot of the code we write ends up asking the same question over and over: out of all of these items, which one matters the most right now? A game picking which enemy to deal with first and an emergency room picking which patient to see next are both asking a version of this question. What makes this tricky is that the items keep changing. New ones show up, the most important one gets handled and leaves, and we have to answer the question all over again.

In this tutorial, we are going to look at a data structure that hands us the biggest item instantly and stays organized as items come and go. We'll finish by building one in JavaScript.

Onwards!

## Always Grabbing the Biggest Number

Let's make this concrete. We have a bunch of numbers, and each number is the priority of some task. Bigger numbers are more urgent. Here is our collection of priorities:

[Diagram: a row of seven array boxes holding 20, 50, 15, 30, 10, 40, and 35 in that order, with index positions 0 through 6 written underneath and the label "priorities" above. Alt: an unsorted array of seven priority numbers.]

Our job is to keep handing out the most urgent task, which right now is **50**, while new tasks keep arriving. If we leave our array unsorted, adding a new priority is easy, but finding the biggest number means looking at all of the items each time someone asks. If we keep our array sorted, the biggest number sits at the end, but adding a new priority means shifting a bunch of items over to make room:

[Diagram: two side-by-side panels. Left panel labeled "Unsorted": the array 20, 50, 15, 30, 10, 40, 35 with a magnifying glass sliding across all seven boxes and the note "find the biggest: check all 7". Right panel labeled "Sorted": the array 10, 15, 20, 30, 35, 40, 50 with a new value 25 dropping in between 20 and 30, and small arrows showing 30, 35, 40, and 50 each shifting one box to the right. Alt: comparing a full scan of an unsorted array with the shifting needed to insert into a sorted array.]

Each approach makes one operation cheap and the other one slow. With a million items and new tasks arriving all the time, that slow operation is going to hurt. What we want is something in between. We don't need all of our numbers to be in order. We need the biggest number to be easy to reach, and we need a cheap way to move the next biggest number into that spot once the biggest one leaves.

## A Tree That Is Kinda Sorted

The in-between arrangement we are looking for comes from a binary tree with a couple of extra rules. If we arrange our seven numbers carefully, our tree looks as follows:

[Diagram: a binary tree with 50 at the root. The second level has 30 on the left and 40 on the right. The third level has 10 and 20 under 30, and 35 and 15 under 40. All nodes are drawn as plain circles in the same color. Alt: a binary tree of seven priority numbers with 50 at the top.]

Our tree follows these rules:

- Each node has at most two children, just like any binary tree.
- All of the levels are completely filled, except possibly the bottom level, and the bottom level fills up from left to right with no gaps.
- The value of each parent is greater than or equal to the values of its children.

Let's focus on the third rule for a moment. Because each parent beats the children below it, and those children beat their own children, the biggest number in the whole tree can't be anywhere except the top. Our **50** sits at the root, and we can grab it without searching for anything.

The third rule doesn't say anything about siblings or cousins, though. Our 30 sits to the left of 40 for no particular reason. Our 35 is bigger than 30, yet 35 lives one level lower, because the 35 node has to be smaller than the 40 node above it and nothing else. This makes for a strange kind of order where the parent-to-child direction is strict and the side-to-side direction is a free-for-all, which reminds me of the org chart at a certain paper company in Scranton:

[Levity: an org chart styled after Dunder Mifflin from The Office, with the regional manager's box at the top labeled 50 and perfectly framed, while the boxes on the bottom row are crooked, overlapping, and one is hanging upside down. Alt: an org chart that is neat at the top and chaotic at the bottom, joking that our tree is ordered from parent to child but not from side to side.]

A binary tree that follows these rules is known as a **heap**, and the third rule is usually called the **heap property**. Because the biggest value lives at the top, this flavor is a **max heap**. If we flip the heap property around so that each parent is less than or equal to the children below, the smallest value ends up at the root instead, and we get a **min heap**. We'll stick with a max heap for the rest of this tutorial, since a min heap is the same idea with the comparisons pointing the other way.

## Adding a Number

A new task shows up with a priority of **45**. Our first job will be to keep the shape of our tree intact, so we add 45 at the first open spot on the bottom level. Our third level is already full, so 45 starts a new level as the left child of 10:

[Diagram: the same tree as before, with a new node 45 attached as the left child of 10 on a new fourth level. The 45 node is outlined in orange. Alt: 45 added as a new leaf below the 10 node.]

The shape is fine, but the heap property is broken. Our 45 is bigger than the parent value of 10, and parents are supposed to win. To fix this, we swap 45 and 10:

[Diagram: the 45 and 10 nodes have traded places, with a curved two-headed arrow between their positions. 45, still outlined in orange, is now the left child of 30, and 10 is the leaf below it. Alt: 45 and 10 swap places.]

We check again. Is 45 bigger than its new parent value of 30? The answer is yes, so we swap those two as well:

[Diagram: 45, outlined in orange, is now the left child of 50, with 30 directly below 45 and 10 below 30. A curved two-headed arrow marks the swap between 45 and 30. Alt: 45 moves up to the second level by swapping with 30.]

Our 45 now has 50 as its parent. Since 45 is smaller than 50, the heap property holds all the way up our tree, and there will be no more swaps:

[Diagram: the full tree with 50 at the root, 45 and 40 on the second level, 30, 20, 35, and 15 on the third level, and 10 as the left child of 30 on the fourth level. Small green check marks sit on the edges from 50 to 45, 45 to 30, and 30 to 10. Alt: a valid heap after 45 has been inserted.]

What we just watched is our new number climbing toward the root one swap at a time until it found a parent bigger than itself. This climb is called **bubbling up** (aka sifting up). Adding any number to a heap follows the same steps:

- Add the new number to the first open spot on the bottom level, filling from left to right.
- Compare the new number with the value of its parent.
- If the new number is bigger, swap the two and repeat the comparison from the new spot.
- Stop when the parent is bigger than or equal to the new number, or when the new number reaches the root.

Not every insert has to climb. Let's add the number **5**, which goes into the next open spot as the right child of 30:

[Diagram: the tree from the previous step with a new node 5, outlined in orange, attached as the right child of 30 on the fourth level, next to 10. Alt: 5 added as a new leaf to the right of 10, below 30.]

Our 5 is smaller than 30. There is nothing to fix, and we are done!

## Taking the Top Number Off

The whole reason we built this tree is to hand out the most urgent task, so let's remove **50**. Pulling the root out leaves a hole at the very top of our tree:

[Diagram: the tree with a dashed empty circle where 50 used to be. The 50 node floats off to the upper right with an arrow labeled "handed out". The rest of the tree is unchanged: 45 and 40, then 30, 20, 35, 15, then 10 and 5. Alt: the root value 50 removed, leaving an empty spot at the top.]

We can't leave the hole there. What we are going to do is take the last node in our tree, which is our **5**, and move 5 into the empty root spot. This keeps our shape rules happy, since the bottom level just loses the node on the far right:

[Diagram: a long orange arrow carrying 5 from its spot as the right child of 30 up into the empty root circle. The old spot where 5 lived is now gone. Alt: the last node, 5, moves up into the root.]

The catch is that we just put the smallest number we have in the most important seat in the house:

[Levity: a tiny, nervous number 5 sitting on the Iron Throne from Game of Thrones, with a large 45 and a large 40 standing on either side, arms crossed, glaring at it. Alt: the small number 5 sitting awkwardly on a throne while bigger numbers look on, joking that 5 does not belong at the top.]

Our 5 is smaller than both of the children below it, so 5 has to move down. Which child do we swap with? We always pick the bigger child, and the bigger of 45 and 40 is 45:

[Diagram: 5 at the root, outlined in orange, with 45 and 40 below it. The 45 node is highlighted green as the bigger child, and a curved two-headed arrow connects 5 and 45. Alt: 5 is compared against its two children, and 45 is picked for the swap.]

We pick the bigger child because the bigger child is going to become the new parent. If we swapped 5 with 40 instead, 40 would end up as the parent of 45, and the heap property would be broken right away.

With 45 at the root, our 5 is one level down and has 30 and 20 as children. The bigger child is 30, and 5 is smaller than 30, so we swap again:

[Diagram: 45 at the root. 5, outlined in orange, has swapped with 30, so 30 is now the left child of 45 and 5 sits on the third level with 10 as its only child. 20 remains as the right child of 30. A curved two-headed arrow marks the swap. Alt: 5 swaps down with 30.]

Our 5 has one child left, the 10 node. Since 5 is smaller than 10, we swap one more time:

[Diagram: the final tree with 45 at the root, 30 and 40 on the second level, 10, 20, 35, and 15 on the third level, and 5 as the left child of 10 on the fourth level. Small green check marks sit on the edges from 45 to 30, 30 to 10, and 10 to 5. Alt: a valid heap once 5 has sunk to the bottom.]

Our 5 is now a leaf with no children, so we are done, and the next most urgent task (45) is waiting at the root. This trip downward is called **bubbling down** (aka sifting down). Bubbling down can also stop early if our moving number is bigger than or equal to both of the children below it.

## Our Tree Lives in an Array

There is one more detail before we write any code. Storing a heap as a bunch of node objects with left and right pointers is a lot of bookkeeping. Because our tree is always filled level by level, left to right, with no gaps, we can line our nodes up in an array in that same order:

[Diagram: the current heap tree (45; 30, 40; 10, 20, 35, 15; 5) with each node labeled by its index from 0 to 7, reading level by level from left to right. Below the tree is the array 45, 30, 40, 10, 20, 35, 15, 5 with matching indices, and thin colored lines connect each tree node to its array box. Alt: the heap tree flattened into an array, level by level.]

We can still find a node's parent or children with a bit of arithmetic on the node's index position:

| What we are looking for | Index position |
| --- | --- |
| Left child | `2 * index + 1` |
| Right child | `2 * index + 2` |
| Parent | `Math.floor((index - 1) / 2)` |

Let's try this with our **40**, which sits at index 2. The left child is at `2 * 2 + 1`, which is index 5, and that holds 35. The right child is at index 6, which holds 15. Going the other way, the parent of index 5 is `Math.floor(4 / 2)`, which is index 0, and that holds our 45. All of this matches our tree:

[Diagram: the array 45, 30, 40, 10, 20, 35, 15, 5 with index 2 (the 40) highlighted in orange. Two arrows go from index 2 to index 5 and index 6, labeled "left: 2 * 2 + 1" and "right: 2 * 2 + 2". A third arrow goes from index 5 back to index 0, labeled "parent: Math.floor(4 / 2)". Alt: index arithmetic finding the children and parent of nodes in the heap array.]

This means bubbling up is a matter of swapping with whatever sits at the parent index, and bubbling down is a matter of swapping with the bigger of the two items at the child indexes.

By now, we have seen how adding and removing work with our tree drawings, and we have seen how that tree folds neatly into an array. It is time to take all of this and turn it into some real JavaScript!

## The Code

Here is one implementation of a max heap:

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

      if (this.items[index] <= this.items[parentIndex]) {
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
      let biggest = index;

      if (leftIndex < length && this.items[leftIndex] > this.items[biggest]) {
        biggest = leftIndex;
      }

      if (rightIndex < length && this.items[rightIndex] > this.items[biggest]) {
        biggest = rightIndex;
      }

      if (biggest === index) {
        break;
      }

      this.#swap(index, biggest);
      index = biggest;
    }
  }

  #swap(a, b) {
    [this.items[a], this.items[b]] = [this.items[b], this.items[a]];
  }
}
```

Our `insert` method pushes the new value onto the end of our array (the first open spot on the bottom level) and calls `#bubbleUp`, which keeps swapping with the parent index until our value is less than or equal to the parent value.

Let's look at our `remove` method more closely:

```javascript
const top = this.items[0];
const last = this.items.pop();

if (this.items.length > 0) {
  this.items[0] = last;
  this.#bubbleDown(0);
}

return top;
```

We hang on to the root value so we can return it, and we pop the last item off our array. If our heap isn't empty yet, that last item goes into the root spot and starts bubbling down.

Inside `#bubbleDown`, we start by assuming the current spot holds the `biggest` value, and we let the left child and the right child each try to beat it (the `< length` checks make sure a child exists first). If neither child wins, our value has found a home, and we break out of the loop.

Let's take our heap for a spin. If we insert our seven priorities in the same order as our first tree, no swaps are needed, and our array will match our drawings:

```javascript
const tasks = new MaxHeap();

[50, 30, 40, 10, 20, 35, 15].forEach((priority) => tasks.insert(priority));

tasks.insert(45);
tasks.insert(5);

console.log(tasks.items);
// [50, 45, 40, 30, 20, 35, 15, 10, 5]

while (tasks.size > 0) {
  console.log(tasks.remove());
}
// 50, 45, 40, 35, 30, 20, 15, 10, 5
```

If you run this in your browser's console, you'll see the array from our walkthrough, followed by our numbers coming out from biggest to smallest. If you insert the numbers in a different order, the array will look different, but the numbers will still come out from biggest to smallest. If we want a min heap instead, we flip the `<=` in `#bubbleUp` to `>=` and the two `>` checks in `#bubbleDown` to `<`.

## How Fast Is This?

Adding and removing both walk a single path between the root and the bottom of our tree. Because a heap's levels are always packed full, the height of that path grows really slowly, and each new level roughly doubles how many nodes we can hold:

[Diagram: four small complete binary trees in a row with heights of 1, 2, 3, and 4 levels. Under each tree is its node count: 1, 3, 7, and 15. A dashed arrow continues to the right with the note "20 levels: about 1,000,000 nodes". Alt: each extra level of a heap roughly doubles the number of nodes it can hold.]

Since 2 to the 20th power is 1,048,576, a heap with a million items is about 20 levels tall, so adding or removing a number takes at most about 20 swaps. Our sorted array might have to shift close to a million items to add a single number. In Big-O terms, inserting and removing are **O(log n)**, and peeking at the top is O(1). Here is how this lines up against our two earlier approaches:

| Operation | Unsorted array | Sorted array | Heap |
| --- | --- | --- | --- |
| Add a number | O(1) | O(n) | O(log n) |
| Look at the biggest | O(n) | O(1) | O(1) |
| Remove the biggest | O(n) | O(1) | O(log n) |

A sorted array actually beats our heap at removing the biggest number. With a heap, though, none of the operations are O(n), and that matters a lot when adds and removes are mixed together all day long.

Heaps are a bit meh at other things, though. If we want to know whether the number 20 is somewhere in our heap, we may have to check all of the items, since siblings and cousins aren't ordered relative to each other. Getting all of our numbers in sorted order also means removing them one at a time...which is exactly what our `while` loop did.

## Where Heaps Show Up

A collection where we keep pulling out the most important item is known as a **priority queue**, and a heap is the usual way to build one. JavaScript doesn't ship with a built-in priority queue, so we end up writing a class like our `MaxHeap` or pulling one in from a library. Here are a few places where we will run into heaps:

- Dijkstra's shortest path algorithm keeps a min heap of distances, so the closest unvisited node is sitting at the root.
- Schedulers can keep upcoming jobs in a min heap ordered by when they are due.
- Finding the top 10 scores out of millions works well with a min heap that holds 10 scores.
- Heap sort puts all of the items into a heap and removes the root over and over, which produces a sorted list in O(n log n) time.

## Conclusion

Alright, it is time to wrap things up. A heap is a binary tree that is packed level by level, where each parent is bigger than the children below it (or smaller, for a min heap). That parent-to-child rule keeps the biggest value at the root. When we add a number, the number goes to the bottom and bubbles up. When we remove the root, the last number takes the root's place and bubbles down. Both trips follow a single path, which is why they take O(log n) time.

Because a heap is loosely sorted, searching for an arbitrary value is slow, and a heap is the wrong tool if we need everything in order all the time. If we need the biggest or smallest item over and over while things keep changing, though, a heap is very hard to beat.

The next time a scheduler hands you the right job at the right moment, there's a good chance some little 5 had to sink all the way to the bottom of a tree to make that happen. If you want to see a heap doing heavy lifting inside a bigger algorithm, Dijkstra's shortest path algorithm is a great next stop.
