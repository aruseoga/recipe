window.onload = function () {


// 先程生成したURL
    const url = 'https://app.rakuten.co.jp/services/api/Recipe/CategoryList/20170426?applicationId=[1062261976428967383]';
    　　　　　　　　　　　　
    $.getJSON(url, (data) => {
        console.log(data.result);
    });


    const btn = document.getElementById("btn");
    //const output = document.getElementById("output");
    const array = [ "https://cookpad.com/recipe/7672196",  "https://cookpad.com/recipe/7672221",  "https://cookpad.com/recipe/7672227",  "https://cookpad.com/recipe/6216882",  "https://cookpad.com/recipe/7672134",  "https://cookpad.com/recipe/7666241",  "https://cookpad.com/recipe/7672204",  "https://cookpad.com/recipe/7666539", ];


    btn.onclick = function () {
        const i = Math.floor(Math.random() * array.length) ;
        location.href=array[i] ;
        
    };

};
