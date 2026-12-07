package com.yuzhou.domain.entity;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.time.LocalDateTime;

@Data
@TableName("artisan")
public class Artisan {
    @TableId(type = IdType.AUTO)
    private Long id;
    private String name;
    private String title;
    private String region;
    private String type;
    private String intro;
    private String avatar;
    private LocalDateTime createTime;
}
