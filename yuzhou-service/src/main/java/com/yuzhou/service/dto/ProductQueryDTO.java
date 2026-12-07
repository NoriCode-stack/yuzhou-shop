package com.yuzhou.service.dto;

import lombok.Data;

@Data
public class ProductQueryDTO {
    private Long categoryId;
    private String keyword;
    private Integer isHerb;
    private String sortBy = "sales";
    private Integer pageNum = 1;
    private Integer pageSize = 12;
}
