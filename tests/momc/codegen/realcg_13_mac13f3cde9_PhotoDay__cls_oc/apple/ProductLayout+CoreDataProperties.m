//
//  ProductLayout+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "ProductLayout+CoreDataProperties.h"

@implementation ProductLayout (CoreDataProperties)

+ (NSFetchRequest<ProductLayout *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"ProductLayout"];
}

@dynamic identifier;
@dynamic labId;
@dynamic name;
@dynamic themeable;
@dynamic associatedOIP;

@end
