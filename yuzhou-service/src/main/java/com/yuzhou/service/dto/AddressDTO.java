package com.yuzhou.service.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import lombok.Data;

@Data
public class AddressDTO {
    private Long id;
    @NotBlank(message = "收货人不能为空")
    private String receiver;
    @NotBlank(message = "联系电话不能为空")
    @Pattern(regexp = "^1[3-9]\\d{9}$", message = "手机号格式不正确")
    private String phone;
    private String province = "河南省";
    private String city = "许昌市";
    private String district = "禹州市";
    @NotBlank(message = "详细地址不能为空")
    private String detail;
    private Integer isDefault = 0;
}
