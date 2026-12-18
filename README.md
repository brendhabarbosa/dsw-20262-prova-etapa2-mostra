## Q1 e- Porque o que foi mudado não foi nenhum campo da model diretamente, só o comportamento. O que já foi cadastrado permanece. As regras passam a valer no Admin porque, ao registrar os models e campos, as validações já vão junto com os campos.

## Q2 e- Evita ataques CSRF e quando um formulário POST é enviando sem ele, fica exposto a esses ataques. 

## Q4 f- Porque foi configurada para isso, e ajuda do método contra ataques CSRF, o csrf token, que torna a exclusão segura e ajuda a prevenir exclusões acidentais, visto que exige confirmação. O acesso da URL é com get.

## Q5 h- (i)Porque o usuário poderia acessar pela URL usando o ID do objeto. A validação precisa ser feita do lado do servidor. (ii)Guarda os dados da sessão e ficam do lado do servidor.