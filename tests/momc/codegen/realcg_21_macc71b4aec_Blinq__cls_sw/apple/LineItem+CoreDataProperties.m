//
//  LineItem+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "LineItem+CoreDataProperties.h"

@implementation LineItem (CoreDataProperties)

+ (NSFetchRequest<LineItem *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"LineItem"];
}

@dynamic cost;
@dynamic identifier;
@dynamic name;
@dynamic type;
@dynamic orders;

@end
