-- Проверка установленной базы в pgAdmin. Запросы только читают данные.
SELECT current_database() AS database_name, current_setting('server_version') AS pg_version,
       (SELECT count(*) FROM information_schema.tables
         WHERE table_schema = 'public' AND table_type = 'BASE TABLE') AS tables,
       (SELECT count(*) FROM pg_catalog.pg_constraint
         WHERE connamespace = 'public'::regnamespace AND contype = 'f') AS foreign_keys;

SELECT (SELECT count(*) FROM public.authentication_user) AS users,
       (SELECT count(*) FROM public.posts_category) AS categories,
       (SELECT count(*) FROM public.posts_post) AS posts,
       (SELECT count(*) FROM public.posts_postviews) AS views,
       (SELECT count(*) FROM public.posts_vote) AS votes;

-- У одной статьи может быть несколько просмотров и несколько реакций.
SELECT p.id, p.title AS "Статья", c.title AS "Категория",
       p.read_time AS "Минут на чтение",
       count(DISTINCT v.id) AS "Просмотры",
       count(DISTINCT v.ip_addr) AS "Разных IP",
       count(DISTINCT r.id) FILTER (WHERE r.type = 'up') AS "Лайки"
  FROM public.posts_post AS p
  JOIN public.posts_category AS c ON c.id = p.category_id
  LEFT JOIN public.posts_postviews AS v ON v.post_id = p.id
  LEFT JOIN public.posts_vote AS r ON r.post_id = p.id
 GROUP BY p.id, c.title
 ORDER BY p.id;
