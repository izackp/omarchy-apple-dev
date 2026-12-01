//
//  LayoutTheme+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "LayoutTheme+CoreDataProperties.h"

@implementation LayoutTheme (CoreDataProperties)

+ (NSFetchRequest<LayoutTheme *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"LayoutTheme"];
}

@dynamic activityId;
@dynamic activityName;
@dynamic identifier;
@dynamic imageUrl;
@dynamic isCustom;
@dynamic layoutId;
@dynamic previewUrl;
@dynamic showLogo;
@dynamic themeName;
@dynamic attributes;
@dynamic fontAttributes;
@dynamic orderItemProductList;

@end
