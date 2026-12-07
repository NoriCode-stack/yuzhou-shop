CREATE TABLE IF NOT EXISTS service_message (
  id bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  user_id bigint NOT NULL COMMENT '提问用户ID',
  sender tinyint NOT NULL DEFAULT 0 COMMENT '0用户 1客服',
  content varchar(500) NOT NULL COMMENT '消息内容',
  is_read tinyint NOT NULL DEFAULT 0 COMMENT '0未读 1已读',
  create_time datetime NOT NULL COMMENT '发送时间',
  PRIMARY KEY (id),
  KEY idx_service_user (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='在线客服消息表';
