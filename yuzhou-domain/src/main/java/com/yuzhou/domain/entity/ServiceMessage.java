package com.yuzhou.domain.entity;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.time.LocalDateTime;

/**
 * 在线客服消息：sender 0 表示用户发出，1 表示客服回复
 */
@Data
@TableName("service_message")
public class ServiceMessage {
    @TableId(type = IdType.AUTO)
    private Long id;
    private Long userId;
    private Integer sender;
    private String content;
    private Integer isRead;
    private LocalDateTime createTime;
}
