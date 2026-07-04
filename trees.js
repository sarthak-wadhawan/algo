class TreeNode {
    constructor(value) {
      this.value = value;
      this.left = null;
      this.right = null;
    }
  }
  function generateTree(arr) {
    if (arr.length === 0) { return null; }
    let root = new TreeNode(arr[0]);
    let queue = [root];
    
    for(let i = 1; i < arr.length; i += 2) {
      let current = queue.shift();
      if (arr[i] !== null) {
        current.left = new TreeNode(arr[i]);
        queue.push(current.left);
      }
      if (arr[i + 1] !== null && arr[i + 1] !== undefined) {
        current.right = new TreeNode(arr[i + 1]);
        queue.push(current.right);
      }
    }
    return root;
  }
  /*  Let's build the following tree with deserialize:
   *
   *              4
   *            /   \
   *          2       5
   *        /   \       \
   *      1       3       7
   *                    /   \
   *                  6      8
   */
  
  let array = [4,2,5,1,3,null,7,null,null,null,null,6,8];
  let tree = generateTree(array);
  
  
  function bfs(root){
    let queue = [root]; //Space: O(N)
    let result = []; //Space: O(N)
  
    while(queue.length>0) { //Time: O(N)
      let current = queue.shift(); //Time: O(N)
      result.push(current.value);
      if(current.right!==null) queue.push(current.right);
      if(current.left!==null) queue.push(current.left);
    }
  
    return result;
  }
  console.log("BFS: ", bfs(tree));
  /*
  If using array to represent queue:
    Time Complexity: O(N) * O(N) => O(N^2)
    
  If using linked list to represent queue:
    Time Complexity: O(N) * O(1) => O(N)
  
  Space Complexity: O(N) + O(N) = O(2N) => O(N)
  */ 
  
  function dfs(root){
    let stack = [root]; //Space: O(N)
    let result = []; //Space: O(N)
  
    while(stack.length>0) { //Time: O(N)
      let current = stack.pop(); //Time: O(1)
      result.push(current.value);
      if(current.right!==null) stack.push(current.right);
      if(current.left!==null) stack.push(current.left);
    }
  
    return result;
  }
  console.log("DFS: ", dfs(tree));
  //Time Complexity: O(N)
  //Space Complexity: O(N) + O(N) = O(2N) => O(N)
  
  let resultPre = [] //Space: O(N)
  function dfsPre(current) { //Time: O(N), Space: O(N)
    if(current === null) { return; }
    
    resultPre.push(current.value);
    dfsPre(current.left);
    dfsPre(current.right);
    
    return resultPre;
  }
  console.log("DFS-Pre:", dfsPre(tree));
  //Time Complexity: O(N)
  //Space Complexity: O(N) + O(N) = O(2N) => O(N)
  
  let resultIn = []
  function dfsIn(current) {
    if(current === null) { return; }
    
    dfsIn(current.left);
    resultIn.push(current.value);
    dfsIn(current.right);
    
    return resultIn;
  }
  console.log("DFS-In:", dfsIn(tree));
  //Time Complexity: O(N)
  //Space Complexity: O(N) + O(N) = O(2N) => O(N)
  
  let resultPost = []
  function dfsPost(current) {
    if(current === null) { return; }
    
    dfsPost(current.left);
    dfsPost(current.right);
    resultPost.push(current.value);
    
    return resultPost;
  }
  console.log("DFS-Post:", dfsPost(tree));
  //Time Complexity: O(N)
  //Space Complexity: O(N) + O(N) = O(2N) => O(N)