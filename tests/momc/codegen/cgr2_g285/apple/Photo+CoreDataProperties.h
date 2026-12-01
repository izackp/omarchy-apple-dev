//
//  Photo+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Photo.h"


NS_ASSUME_NONNULL_BEGIN

@interface Photo (CoreDataProperties)

+ (NSFetchRequest<Photo *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *URL;
@property (nullable, nonatomic, copy) NSDecimalNumber *x8;
@property (nullable, nonatomic, retain) B *NSThing;
@property (nullable, nonatomic, retain) Photo *kids;

@end

NS_ASSUME_NONNULL_END
